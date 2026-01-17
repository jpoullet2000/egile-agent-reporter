"""MCP client for Reporter service."""

from __future__ import annotations

import httpx
import logging
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)


class ReporterMCPClient:
    """Client for connecting to the Reporter MCP server."""

    def __init__(
        self,
        host: str = "localhost",
        port: int = 8004,
        transport: str = "sse",
        command: Optional[str] = None,
        timeout: float = 60.0,
    ):
        """
        Initialize the MCP client.

        Args:
            host: MCP server host
            port: MCP server port
            transport: Transport type ("sse" or "stdio")
            command: Command to start MCP server (for stdio)
            timeout: Request timeout
        """
        self.host = host
        self.port = port
        self.transport = transport
        self.command = command
        self.timeout = timeout
        self.base_url = f"http://{host}:{port}"
        self._client: Optional[httpx.AsyncClient] = None

    async def connect(self) -> None:
        """Connect to the MCP server."""
        self._client = httpx.AsyncClient(base_url=self.base_url, timeout=self.timeout)
        logger.info(f"MCP client connected to {self.base_url}")

    async def disconnect(self) -> None:
        """Disconnect from the MCP server."""
        if self._client:
            await self._client.aclose()
            logger.info("MCP client disconnected")

    async def call_tool(self, tool_name: str, arguments: Dict[str, Any]) -> Any:
        """
        Call an MCP tool.

        Args:
            tool_name: Name of the tool to call
            arguments: Tool arguments

        Returns:
            Tool result
        """
        if not self._client:
            raise RuntimeError("Client not connected. Call connect() first.")

        response = await self._client.post(
            "/mcp/tools/call",
            json={"name": tool_name, "arguments": arguments},
        )
        response.raise_for_status()
        return response.json()

    async def create_report(
        self,
        title: str,
        sections: List[Dict[str, Any]],
        format: str = "pdf",
        output_path: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Create a report."""
        return await self.call_tool(
            "create_report",
            {
                "title": title,
                "sections": sections,
                "format": format,
                "output_path": output_path,
            },
        )

    async def markdown_to_pdf(
        self, markdown: str, output_path: str, title: Optional[str] = None
    ) -> Dict[str, Any]:
        """Convert markdown to PDF."""
        return await self.call_tool(
            "markdown_to_pdf",
            {"markdown": markdown, "output_path": output_path, "title": title},
        )

    async def markdown_to_pptx(
        self, markdown: str, output_path: str, title: Optional[str] = None
    ) -> Dict[str, Any]:
        """Convert markdown to PowerPoint."""
        return await self.call_tool(
            "markdown_to_pptx",
            {"markdown": markdown, "output_path": output_path, "title": title},
        )

    async def create_data_visualization(
        self,
        data: Dict[str, Any],
        chart_type: str,
        output_path: str,
        title: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Create a data visualization."""
        return await self.call_tool(
            "create_data_visualization",
            {
                "data": data,
                "chart_type": chart_type,
                "output_path": output_path,
                "title": title,
            },
        )

    async def create_investment_report(
        self,
        portfolio_data: Dict[str, Any],
        output_format: str = "pdf",
        output_path: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Create an investment report."""
        return await self.call_tool(
            "create_investment_report",
            {
                "portfolio_data": portfolio_data,
                "output_format": output_format,
                "output_path": output_path,
            },
        )
