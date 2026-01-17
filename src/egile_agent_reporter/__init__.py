"""Egile Agent Reporter - Professional report generation agent."""

__version__ = "0.1.0"

from egile_agent_reporter.plugin import ReporterPlugin

__all__ = ["ReporterPlugin"]


def run_all():
    """Run both MCP server and AgentOS together."""
    from egile_agent_reporter.run_server import main
    main()
