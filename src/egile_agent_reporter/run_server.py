"""Run both MCP server and AgentOS together."""

import asyncio
import logging
import os
import signal
import sys
from pathlib import Path

from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


async def run_mcp_server():
    """Run the MCP server."""
    from egile_mcp_reporter.server import main as mcp_main
    
    logger.info("Starting MCP server...")
    mcp_main()


async def run_agentos():
    """Run AgentOS with the reporter plugin."""
    import uvicorn
    from egile_agent_core import create_agent
    from egile_agent_reporter.plugin import ReporterPlugin
    
    # Get configuration
    mcp_port = int(os.getenv("MCP_PORT", "8004"))
    agentos_host = os.getenv("AGENTOS_HOST", "0.0.0.0")
    agentos_port = int(os.getenv("AGENTOS_PORT", "8000"))
    
    # Create agent with reporter plugin
    agent = create_agent(
        name="Reporter Agent",
        description="Professional report generation in PDF, PowerPoint, HTML formats",
        model="xai/grok-2-1212",  # or configure via env
        plugins=[
            ReporterPlugin(
                mcp_port=mcp_port,
                use_mcp=True,
            )
        ],
    )
    
    logger.info(f"Starting AgentOS on {agentos_host}:{agentos_port}")
    
    # Run AgentOS
    config = uvicorn.Config(
        app=agent.get_agentos_app(),
        host=agentos_host,
        port=agentos_port,
        log_level="info",
    )
    server = uvicorn.Server(config)
    await server.serve()


def main():
    """Main entry point."""
    logger.info("=" * 60)
    logger.info("Egile Agent Reporter - Starting Complete System")
    logger.info("=" * 60)
    
    mcp_port = os.getenv("MCP_PORT", "8004")
    agentos_port = os.getenv("AGENTOS_PORT", "8000")
    
    logger.info(f"MCP Server will run on port {mcp_port}")
    logger.info(f"AgentOS will run on port {agentos_port}")
    logger.info("=" * 60)
    
    # For now, run MCP server directly
    # In production, you'd want to run both in separate processes
    from egile_mcp_reporter.server import main as mcp_main
    mcp_main()


if __name__ == "__main__":
    main()
