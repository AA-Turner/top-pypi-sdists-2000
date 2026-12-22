"""The agent settings: ``config``, the ``AgentConfig`` that resolves the agent URLs.

``_agent`` stays a verbatim port of dd-trace-py's ``ddtrace.internal.settings._agent``. This module is the
public name of its configuration, so a package can send to the agent the environment configures (for
example ``config.trace_agent_url``).
"""

from ._agent import config

__all__ = ["config"]
