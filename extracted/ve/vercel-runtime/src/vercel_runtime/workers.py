"""Compatibility re-exports for older `@vercel/python` builds.

New code should import `vercel_runtime.subscribers` for `vercel-queue`
subscribers or `vercel_runtime.legacy.workers` for legacy `vercel-workers`
bootstrapping.
"""

from __future__ import annotations

from vercel_runtime.legacy.workers import (
    has_worker_services,
    is_worker_service,
    maybe_bootstrap_worker_service_app,
    prepare_worker_environment,
)
from vercel_runtime.subscribers import (
    bootstrap_queue_service_app,
    create_queue_service_app,
    install_queue_integrations,
    is_dev_queue_serving,
)

__all__ = [
    "bootstrap_queue_service_app",
    "create_queue_service_app",
    "has_worker_services",
    "install_queue_integrations",
    "is_dev_queue_serving",
    "is_worker_service",
    "maybe_bootstrap_worker_service_app",
    "prepare_worker_environment",
]
