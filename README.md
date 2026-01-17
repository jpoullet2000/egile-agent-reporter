# Egile Agent Reporter

Conversational AI agent for generating professional reports in multiple formats through natural language interaction.

## Features

- **Natural Language Interface**: Create reports through conversation
- **Multiple Formats**: PDF, PowerPoint, HTML, Markdown
- **Data Visualization**: Charts, graphs, tables
- **MCP Integration**: Connects to egile-mcp-reporter for report generation
- **AgentOS Compatible**: Works with Agent UI for web-based interaction
- **Hub Integration**: Auto-discovered by egile-agent-hub for multi-agent workflows
- **Professional Templates**: Pre-built templates for common report types
- **Reusable**: Can be invoked by other agents (investment, prospects, etc.)

## Installation

### Quick Install (Recommended)

**Windows**:
```bash
.\install.bat
```

**Linux/Mac**:
```bash
chmod +x install.sh
./install.sh
```

This will automatically install both egile-mcp-reporter and egile-agent-reporter.

### Manual Install

```bash
# Install both agent and MCP server
pip install -e .
pip install -e ../egile-mcp-reporter
```

### With egile-agent-core

```bash
# If egile-agent-core is not installed
pip install egile-agent-core
```

## Configuration

Create a `.env` file:

```bash
# LLM API Keys (at least one required)
XAI_API_KEY=your_xai_key_here
MISTRAL_API_KEY=your_mistral_key_here
OPENAI_API_KEY=your_openai_key_here

# MCP Server
MCP_HOST=localhost
MCP_PORT=8004
MCP_TRANSPORT=sse

# AgentOS
AGENTOS_HOST=0.0.0.0
AGENTOS_PORT=8000

# Output
OUTPUT_DIR=./reports
DEFAULT_FORMAT=pdf
```

## Usage

### Run Complete System (MCP + AgentOS)

**Windows**:
```bash
# Using start script
.\start.bat

# Or directly
reporter
```

**Linux/Mac**:
```bash
# Using start script
./start.sh

# Or directly
reporter
```

Alternatively via Python:
```bash
python -m egile_agent_reporter.run_server
```

Then:
1. MCP server runs on port 8004
2. AgentOS runs on port 8000
3. Connect Agent UI to http://localhost:8000

### Run Components Separately

```bash
# Terminal 1: MCP server only
reporter-mcp

# Terminal 2: AgentOS only
reporter-agent
```

### Use via egile-agent-hub

Add to your `agents.yaml`:

```yaml
agents:
  reporter:
    enabled: true
    name: "Report Generator"
    description: "Creates professional reports in PDF, PowerPoint, HTML formats"
    module: "egile_agent_reporter"
    plugin_class: "ReporterPlugin"
    mcp_port: 8004
```

Then start the hub:

```bash
agent-hub
```

### Natural Language Examples

```
User: "Create a PDF report titled 'Q4 Results' with my sales data"
Agent: [Generates professional PDF report]

User: "Convert this markdown to PowerPoint"
Agent: [Creates presentation from markdown]

User: "Make a bar chart showing sales by region"
Agent: [Generates chart visualization]

User: "Create an investment report from this portfolio data"
Agent: [Uses investment template to create formatted report]
```

## Integration with Other Agents

Other agents can use the reporter via the hub:

```python
# From investment agent
await hub.call_agent(
    "reporter",
    action="create_investment_report",
    portfolio_data=portfolio_data,
    format="pdf"
)
```

## Report Templates

### Investment Report
Professional portfolio reports with holdings, recommendations, and performance metrics.

### Business Report
Executive summaries, metrics, and insights for business data.

### Data Analysis Report
Charts, graphs, tables for data analysis results.

### Custom Reports
Build your own with structured sections.

## Output Formats

- **PDF**: High-quality, print-ready documents
- **PowerPoint**: Professional presentations
- **HTML**: Interactive web reports
- **Markdown**: Clean, editable documents

## Architecture

```
egile-agent-reporter/
├── src/egile_agent_reporter/
│   ├── __init__.py         # Plugin entry point
│   ├── plugin.py           # Agent plugin implementation
│   ├── run_server.py       # Combined MCP + AgentOS runner
│   ├── run_mcp.py          # MCP-only runner
│   └── run_agent.py        # AgentOS-only runner
└── tests/
```

## License

MIT License - see LICENSE file for details.
