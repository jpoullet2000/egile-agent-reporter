#!/bin/bash
# Installation script for Egile Reporter Agent (Linux/Mac)

echo "========================================"
echo "Egile Reporter Agent - Installation"
echo "========================================"
echo

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python is not installed"
    echo "Please install Python 3.10 or higher"
    exit 1
fi

echo "Installing egile-mcp-reporter..."
cd ../egile-mcp-reporter
pip install -e .
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install egile-mcp-reporter"
    exit 1
fi

echo
echo "Installing egile-agent-reporter..."
cd ../egile-agent-reporter
pip install -e .
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install egile-agent-reporter"
    exit 1
fi

echo
echo "========================================"
echo "Additional Dependencies"
echo "========================================"
echo
echo "For PDF generation, you need WeasyPrint dependencies."
echo
echo "On Ubuntu/Debian:"
echo "  sudo apt-get install -y python3-cffi python3-brotli libpango-1.0-0 libpangoft2-1.0-0"
echo
echo "On macOS:"
echo "  brew install pango"
echo

echo
echo "========================================"
echo "Installation Complete!"
echo "========================================"
echo
echo "To run the reporter agent:"
echo "  reporter              - Run both MCP server and agent"
echo "  reporter-mcp          - Run only MCP server"
echo "  reporter-agent        - Run only agent with web UI"
echo
echo "The agent will be available at http://localhost:8000"
echo "MCP server will run on port 8004"
echo
