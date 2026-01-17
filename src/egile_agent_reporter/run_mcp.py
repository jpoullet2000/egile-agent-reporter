"""Run only the MCP server."""

import logging
from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)


def run_mcp_only():
    """Run only the MCP server."""
    from egile_mcp_reporter.server import main
    main()


if __name__ == "__main__":
    run_mcp_only()
