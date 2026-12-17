"""Serve Trio ASGI applications from uvicorn.

Uvicorn runs on asyncio, and Trio runs as a guest on the same event loop via
`trio.lowlevel.start_guest_run`. Everything stays on one thread, and Trio's
run context remains active there between guest ticks, so each side calls the
other directly:

  asyncio -> trio: `nursery.start_soon` starts the application call as a Trio
      task, which captures its outcome and resolves an asyncio future.
  trio -> asyncio: the application's `receive` and `send` run as eagerly
      started asyncio tasks, which wake Trio with `Event.set` when they
      finish.

This module imports Trio, so import it only once the application's
dependencies are on `sys.path`.
"""

from __future__ import annotations

import asyncio
from typing import TYPE_CHECKING, Any

import outcome
import sniffio
import trio

if TYPE_CHECKING:
    from collections.abc import Awaitable, Callable

type _Scope = dict[str, Any]
type _Message = dict[str, Any]
type _Receive = Callable[[], Awaitable[_Message]]
type _Send = Callable[[_Message], Awaitable[None]]
type _App = Callable[[_Scope, _Receive, _Send], Awaitable[None]]


def _call_into_asyncio[*Args, T](
    fn: Callable[[*Args], Awaitable[T]],  # asyncio coroutine
) -> Callable[[*Args], Awaitable[T]]:
    # trio coroutine
    async def wrapper(*args: *Args) -> T:
        done = trio.Event()

        # asyncio coroutine
        async def _fn() -> T:
            try:
                return await fn(*args)
            finally:
                done.set()

        # An eagerly-completed call only sees a cancel in done.wait(), after
        # it finished, and then returns its result; without this check a
        # loop of such calls could never be cancelled.
        await trio.lowlevel.checkpoint_if_cancelled()
        # The eager first step runs inside trio's guest tick, where trio has
        # set sniffio's thread-local to "trio"; clear it so asyncio code
        # (anyio included) detects asyncio.
        prev_library, sniffio.thread_local.name = (
            sniffio.thread_local.name,
            None,
        )
        try:
            task = asyncio.Task(
                _fn(), loop=asyncio.get_running_loop(), eager_start=True
            )
        finally:
            sniffio.thread_local.name = prev_library
        try:
            await done.wait()
        except trio.Cancelled:
            # Cancel the asyncio task and wait for it with cancels
            # protected against
            task.cancel()
            with trio.CancelScope(shield=True):
                await done.wait()
            if task.cancelled():
                raise
        return task.result()

    return wrapper


def _call_into_trio[*Args, T](
    nursery: trio.Nursery,
    fn: Callable[[*Args], Awaitable[T]],  # trio coroutine
) -> Callable[[*Args], Awaitable[T]]:
    # asyncio coroutine
    async def wrapper(*args: *Args) -> T:
        loop = asyncio.get_running_loop()
        cancel_scope = trio.CancelScope()
        done: asyncio.Future[None] = loop.create_future()
        result: outcome.Outcome[T] | None = None

        # trio coroutine
        async def _fn() -> None:
            nonlocal result
            with cancel_scope:
                result = await outcome.acapture(fn, *args)
                if not done.done():
                    done.set_result(None)

        nursery.start_soon(_fn)
        # Wait until the call is actually finished; if we get
        # cancelled, cancel the inner cancel scope but keep waiting.
        # Cancelling us also cancels the future we were awaiting, so
        # wait on a fresh one.
        while result is None:
            try:
                await done
            except asyncio.CancelledError:
                cancel_scope.cancel()
                done = loop.create_future()

        try:
            return result.unwrap()
        except* trio.Cancelled:
            raise asyncio.CancelledError from None

    return wrapper


class _GuestRun:
    """The trio guest run hosted on one asyncio event loop."""

    def __init__(
        self, loop: asyncio.AbstractEventLoop, on_exit: Callable[[], object]
    ) -> None:
        self._started = asyncio.Event()
        self._nursery: trio.Nursery | None = None
        self._cancel_scope = trio.CancelScope()
        done: asyncio.Future[outcome.Outcome[None]] = loop.create_future()

        def on_done(result: outcome.Outcome[None]) -> None:
            on_exit()
            done.set_result(result)
            self._started.set()

        trio.lowlevel.start_guest_run(
            self._trio_main,
            run_sync_soon_threadsafe=loop.call_soon_threadsafe,
            run_sync_soon_not_threadsafe=loop.call_soon,
            done_callback=on_done,
            host_uses_signal_set_wakeup_fd=True,
        )
        # Task to handle stopping: asyncio.run will cancel all tasks,
        # which will cause the _stopper task to wake up and cancel our
        # trio task group, then wait for it to finish.
        self._stopper = asyncio.Task(
            self._stop_at_exit(done), loop=loop, eager_start=True
        )

    # asyncio coroutine
    async def nursery(self) -> trio.Nursery:
        await self._started.wait()
        assert self._nursery is not None
        return self._nursery

    # trio coroutine
    async def _trio_main(self) -> None:
        with self._cancel_scope:
            async with trio.open_nursery() as nursery:
                self._nursery = nursery
                self._started.set()
                await trio.sleep_forever()

    # asyncio coroutine
    async def _stop_at_exit(
        self, done: asyncio.Future[outcome.Outcome[None]]
    ) -> None:
        # Runs until `asyncio.run` cancels it at exit, which then runs the
        # loop until this task finishes.
        try:
            await asyncio.shield(done)
        except asyncio.CancelledError:
            self._cancel_scope.cancel()
            # If we take a *second* cancel, then we'll just let everything
            # kind of blow up.
            (await done).unwrap()
            return

        # The guest run ended before shutdown, which means it crashed.
        # Nothing awaits this task, so report it now rather than as a
        # "Task exception was never retrieved" whenever it's collected.
        result = done.result()
        message = "trio guest run exited before shutdown"
        asyncio.get_running_loop().call_exception_handler(
            {
                "message": message,
                "exception": result.error
                if isinstance(result, outcome.Error)
                else RuntimeError(message),
            }
        )


class TrioGuestASGI:
    """Run a Trio ASGI application under an asyncio ASGI server.

    Each event loop that calls the application gets its own trio guest run,
    started on that loop's first ASGI call, as ASGI runs one lifespan per
    event loop.
    """

    def __init__(self, app: _App) -> None:
        self._app = app
        self._runs: dict[asyncio.AbstractEventLoop, _GuestRun] = {}

    # asyncio coroutine
    async def __call__(
        self, scope: _Scope, receive: _Receive, send: _Send
    ) -> None:
        loop = asyncio.get_running_loop()
        run = self._runs.get(loop)
        if run is None:
            run = self._runs[loop] = _GuestRun(
                loop, lambda: self._runs.pop(loop, None)
            )
        nursery = await run.nursery()

        await _call_into_trio(nursery, self._app)(
            scope,
            _call_into_asyncio(receive),
            _call_into_asyncio(send),
        )
