# Egile Agent Reporter - Hub Integration

This document describes how to integrate the Reporter Agent with egile-agent-hub.

## Quick Setup

### 1. Install Reporter Agent

```bash
cd egile-agent-reporter
pip install -e .
cd ../egile-mcp-reporter
pip install -e .
```

### 2. Add to agents.yaml

Add this to your `egile-agent-hub/agents.yaml`:

```yaml
agents:
  reporter:
    enabled: true
    name: "Report Generator"
    description: "Creates professional reports in PDF, PowerPoint, HTML, and Markdown formats with data visualization support"
    module: "egile_agent_reporter"
    plugin_class: "ReporterPlugin"
    mcp_port: 8004
    priority: 80
    tags:
      - reporting
      - pdf
      - powerpoint
      - visualization
```

### 3. Start the Hub

```bash
cd egile-agent-hub
agent-hub
```

The reporter will be auto-discovered and available to other agents.

## Using Reporter from Other Agents

### From Investment Agent

The investment agent can call the reporter to create professional reports:

```python
# In investment agent plugin
async def create_professional_report(self):
    portfolio_data = self._investment_service.generate_portfolio_report()
    
    # Call reporter agent via hub
    result = await self._agent.hub.call_agent(
        "reporter",
        action="create_investment_report",
        portfolio_data=portfolio_data,
        output_format="pdf"
    )
    return result
```

### From Scheduler

The scheduler can generate reports as part of scheduled jobs:

```yaml
jobs:
  - name: "weekly_investment_report"
    schedule: "0 9 * * MON"
    agent: "investment"
    task: "Generate weekly portfolio report in PDF format"
    output:
      type: "pdf"
      path: "output/investments"
```

## Available Report Tools

When integrated with the hub, the reporter provides these tools to other agents:

1. **create_report**: General-purpose report creation
2. **markdown_to_pdf**: Convert markdown to PDF
3. **markdown_to_pptx**: Convert markdown to PowerPoint
4. **create_data_visualization**: Generate charts and graphs
5. **create_investment_report**: Specialized investment template

## Report Formats

- **PDF**: High-quality, print-ready documents with WeasyPrint
- **PowerPoint**: Professional presentations with python-pptx
- **HTML**: Interactive web reports with responsive design
- **Markdown**: Clean, editable text documents

## Configuration

The reporter respects these environment variables:

```bash
MCP_PORT=8004            # MCP server port
OUTPUT_DIR=./reports     # Output directory
DEFAULT_FORMAT=pdf       # Default output format
```

## Example Usage

### Direct Call from Hub

```bash
# Via agent-hub CLI
> Use reporter to create a PDF report titled "Q4 Results"
```

### Programmatic Integration

```python
from egile_agent_core import Agent
from egile_agent_reporter import ReporterPlugin

# Add reporter to any agent
agent = Agent(
    name="My Agent",
    plugins=[ReporterPlugin()]
)

# Use reporter tools
await agent.tools.create_report(
    title="My Report",
    sections=[
        {"type": "text", "title": "Overview", "content": "..."},
        {"type": "table", "data": [...], "columns": [...]}
    ],
    format="pdf"
)
```

## Benefits of Hub Integration

1. **Reusable**: Any agent can generate professional reports
2. **Consistent**: All reports use the same professional templates
3. **Flexible**: Supports multiple formats and visualization types
4. **Centralized**: Single reporter service for all agents
5. **Scalable**: Can handle reports from multiple agents simultaneously

## See Also

- [README.md](README.md) - Main documentation
- [egile-mcp-reporter/README.md](../egile-mcp-reporter/README.md) - MCP server docs
- [egile-agent-hub/README.md](../egile-agent-hub/README.md) - Hub documentation
