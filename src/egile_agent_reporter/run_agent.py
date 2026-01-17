"""Run only the AgentOS (without MCP server)."""

import logging
import os
import uvicorn
from dotenv import load_dotenv

from egile_agent_core import create_agent
from egile_agent_reporter.plugin import ReporterPlugin

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


def run_agent_only():
    """Run only AgentOS (assumes MCP server is already running)."""
    mcp_host = os.getenv("MCP_HOST", "localhost")
    mcp_port = int(os.getenv("MCP_PORT", "8004"))
    agentos_host = os.getenv("AGENTOS_HOST", "0.0.0.0")
    agentos_port = int(os.getenv("AGENTOS_PORT", "8000"))
    
    # Create agent
    agent = create_agent(
        name="Reporter Agent",
        description="Professional report generation in PDF, PowerPoint, HTML formats",
        model=os.getenv("AGENT_MODEL", "xai/grok-2-1212"),
        plugins=[
            ReporterPlugin(
                mcp_host=mcp_host,
                mcp_port=mcp_port,
                use_mcp=True,
            )
        ],
    )
    
    logger.info(f"Starting Reporter Agent on {agentos_host}:{agentos_port}")
    logger.info(f"Connecting to MCP server at {mcp_host}:{mcp_port}")
    
    # Run AgentOS
    uvicorn.run(
        agent.get_agentos_app(),
        host=agentos_host,
        port=agentos_port,
        log_level="info",
    )


if __name__ == "__main__":
    run_agent_only()
