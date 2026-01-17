"""Reporter plugin for Egile Agent Core."""

from __future__ import annotations

import json
import logging
from typing import TYPE_CHECKING, Any, Dict, List, Optional

from egile_agent_core.plugins import Plugin

if TYPE_CHECKING:
    from egile_agent_core.agent import Agent

logger = logging.getLogger(__name__)


class ReporterPlugin(Plugin):
    """
    Plugin that provides professional report generation capabilities.
    
    This plugin integrates with the egile-mcp-reporter MCP server to enable
    AI agents to create reports in multiple formats (PDF, PowerPoint, HTML, Markdown).
    """

    def __init__(
        self,
        mcp_host: str = "localhost",
        mcp_port: int = 8004,
        mcp_transport: str = "sse",
        mcp_command: Optional[str] = None,
        timeout: float = 60.0,
        use_mcp: bool = True,
    ):
        """
        Initialize the Reporter plugin.

        Args:
            mcp_host: Host where the MCP server is running
            mcp_port: Port where the MCP server is running
            mcp_transport: Transport mode - "stdio" or "sse"
            mcp_command: Command to start MCP server (for stdio transport)
            timeout: Request timeout in seconds
            use_mcp: If True, use MCP client; if False, use direct service
        """
        self.mcp_host = mcp_host
        self.mcp_port = mcp_port
        self.mcp_transport = mcp_transport
        self.mcp_command = mcp_command or "python -m egile_mcp_reporter.server"
        self.timeout = timeout
        self.use_mcp = use_mcp
        self._client: Optional[Any] = None
        self._report_service = None
        self._agent: Optional[Agent] = None

    @property
    def name(self) -> str:
        """Plugin name for registration."""
        return "reporter"

    @property
    def description(self) -> str:
        """Plugin description."""
        return (
            "Creates professional reports in multiple formats (PDF, PowerPoint, HTML, Markdown). "
            "Supports data visualization, tables, charts, and specialized templates for investment reports, "
            "business reports, and data analysis."
        )

    @property
    def version(self) -> str:
        """Plugin version."""
        return "0.1.0"

    @property
    def mcp_server_module(self) -> str:
        """MCP server module path."""
        return "egile_mcp_reporter.server"

    async def on_agent_start(self, agent: Agent) -> None:
        """Called when the agent starts."""
        self._agent = agent
        
        if self.use_mcp:
            # Use MCP client
            from egile_agent_reporter.mcp_client import ReporterMCPClient
            
            self._client = ReporterMCPClient(
                host=self.mcp_host,
                port=self.mcp_port,
                transport=self.mcp_transport,
                command=self.mcp_command,
                timeout=self.timeout,
            )
            
            await self._client.connect()
            logger.info(f"Reporter MCP client connected on port {self.mcp_port}")
        else:
            # Use direct service
            from egile_mcp_reporter.report_service import ReportService
            
            self._report_service = ReportService()
            logger.info("Reporter service initialized (direct mode)")

    async def on_agent_stop(self, agent: Agent) -> None:
        """Called when the agent stops."""
        if self._client:
            await self._client.disconnect()
            logger.info("Reporter MCP client disconnected")

    def get_tool_functions(self) -> dict:
        """
        Get tool functions for the agent.
        
        Returns:
            Dictionary mapping tool names to tool functions
        """
        if self.use_mcp:
            # MCP mode - tools will be provided via MCP client
            return {}
        else:
            # Direct mode - provide service methods as tools
            return {
                "create_report": self._create_report,
                "markdown_to_pdf": self._markdown_to_pdf,
                "markdown_to_pptx": self._markdown_to_pptx,
                "create_data_visualization": self._create_data_visualization,
            }

    async def _create_report(
        self,
        title: str,
        sections: List[Dict[str, Any]],
        format: str = "pdf",
        output_path: Optional[str] = None,
    ) -> str:
        """Create a comprehensive report from structured data."""
        result = self._report_service.create_report(
            title=title, sections=sections, format=format, output_path=output_path
        )
        
        if result["status"] == "success":
            return f"✅ Created {format.upper()} report: {result['output_path']}\nSize: {result['size']:,} bytes"
        else:
            return f"❌ Error: {result.get('message', 'Unknown error')}"

    async def _markdown_to_pdf(
        self, markdown: str, output_path: str, title: Optional[str] = None
    ) -> str:
        """Convert markdown to PDF."""
        result = self._report_service.markdown_to_pdf(
            markdown=markdown, output_path=output_path, title=title
        )
        
        if result["status"] == "success":
            return f"✅ Created PDF: {result['output_path']}\nSize: {result['size']:,} bytes"
        else:
            return f"❌ Error: {result.get('message', 'Unknown error')}"

    async def _markdown_to_pptx(
        self, markdown: str, output_path: str, title: Optional[str] = None
    ) -> str:
        """Convert markdown to PowerPoint."""
        result = self._report_service.markdown_to_pptx(
            markdown=markdown, output_path=output_path, title=title
        )
        
        if result["status"] == "success":
            return f"✅ Created PowerPoint: {result['output_path']}\nSlides: {result.get('slides', 'N/A')}"
        else:
            return f"❌ Error: {result.get('message', 'Unknown error')}"

    async def _create_data_visualization(
        self,
        data: Dict[str, Any],
        chart_type: str,
        output_path: str,
        title: Optional[str] = None,
    ) -> str:
        """Create a data visualization chart."""
        result = self._report_service.create_data_visualization(
            data=data, chart_type=chart_type, output_path=output_path, title=title
        )
        
        if result["status"] == "success":
            return f"✅ Created {chart_type} chart: {result['output_path']}"
        else:
            return f"❌ Error: {result.get('message', 'Unknown error')}"

    def get_instructions(self) -> str:
        """Get instructions for the agent on how to use this plugin."""
        return """
You have access to professional report generation tools:

1. **create_report**: Generate reports in PDF, PowerPoint, HTML, or Markdown
   - Supports multiple section types: text, tables, lists, charts
   - Professional formatting and styling

2. **markdown_to_pdf**: Convert markdown text to PDF documents
   - Supports markdown formatting, tables, lists

3. **markdown_to_pptx**: Convert markdown to PowerPoint
   - Use ## headers to create new slides

4. **create_data_visualization**: Generate charts and graphs
   - Supports bar, line, pie, scatter charts

5. **create_investment_report**: Specialized template for investment data
   - Automatically formats portfolio holdings, recommendations

When creating reports:
- Ask the user what format they prefer (PDF, PowerPoint, HTML)
- For data-heavy reports, use tables and charts
- For investment reports, use the specialized template
- Suggest appropriate visualizations for numerical data
"""
