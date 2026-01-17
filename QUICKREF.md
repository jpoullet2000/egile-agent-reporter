# Quick Reference - Reporter Agent

## Installation

```bash
# Windows
install.bat

# Linux/Mac
chmod +x install.sh && ./install.sh
```

**Additional Requirements (Windows)**:
```bash
# For PDF generation
choco install gtk-runtime

# For charts
pip install kaleido
```

## Starting the Agent

```bash
# Full system
reporter

# Or use start scripts
start.bat  # Windows
./start.sh # Linux/Mac

# MCP server only
reporter-mcp

# Agent only (requires MCP server running separately)
reporter-agent
```

Access web UI at: `http://localhost:8000`  
MCP server runs on: `http://localhost:8004`

## Common Commands

### Creating Reports

```
Create a PDF report titled "Q4 Results"
Generate a PowerPoint presentation about our sales data
Make an HTML report for the marketing team
Convert this markdown to PDF
```

### Investment Reports

```
Create a professional investment report
Generate a portfolio report in PowerPoint format
Make a PDF report of my investment holdings
```

### Data Visualization

```
Create a bar chart showing sales by region
Generate a pie chart of market share
Make a line chart of stock performance over time
```

### Format Conversion

```
Convert this markdown to PowerPoint
Turn this data into a PDF report
Create an HTML version of this report
```

## Report Formats

| Format | Command Example |
|--------|----------------|
| **PDF** | "Create a PDF report..." |
| **PowerPoint** | "Generate a PowerPoint presentation..." |
| **HTML** | "Make an HTML report..." |
| **Markdown** | "Create a markdown document..." |

## Report Sections

When creating custom reports, you can include:

- **Text sections**: Formatted content with markdown support
- **Tables**: Data in tabular format with headers
- **Lists**: Bullet points or numbered lists
- **Charts**: Bar, line, pie, scatter plots

### Example Request

```
Create a PDF report titled "Sales Analysis" with:
- An executive summary section
- A table showing sales by region
- A bar chart comparing monthly performance
- A recommendations section
```

## Integration with Other Agents

### From Investment Agent

```
Generate a professional PDF report of my portfolio
```

The investment agent automatically calls the reporter to create professional reports.

### From Scheduler

Reports can be generated on schedule via `egile-agent-scheduler`:

```yaml
jobs:
  - name: "weekly_report"
    schedule: "0 9 * * MON"
    agent: "investment"
    task: "Create professional PDF portfolio report"
```

## Output Locations

- Default: `./reports/` directory
- Custom: Specify path in request, e.g., "Save to output/investments/"

## File Naming

Reports are automatically named with timestamps:
- `report_title_20260114_103000.pdf`
- `investment_report_20260114_103000.pptx`

## Troubleshooting

### PDF Generation Fails

```bash
# Install GTK3 (Windows)
choco install gtk-runtime

# Linux
sudo apt-get install -y python3-cffi python3-brotli libpango-1.0-0 libpangoft2-1.0-0

# macOS
brew install pango
```

### Charts Not Rendering

```bash
pip install kaleido
```

### MCP Server Not Starting

```bash
# Check port availability
netstat -ano | findstr :8004

# Use different port
set MCP_PORT=8005
reporter
```

## Quick Examples

### 1. Simple PDF Report
```
Create a PDF report titled "Weekly Summary" with an overview section saying "All systems operational"
```

### 2. Investment Portfolio Report
```
Generate a professional PDF investment report for my portfolio
```

### 3. Markdown to PowerPoint
```
Convert this markdown to a PowerPoint presentation:

# Sales Review
## Q4 Performance
- Revenue increased 20%
- New customers: 150

## Challenges
- Market competition
- Supply chain issues
```

### 4. Data Visualization
```
Create a bar chart showing these sales figures:
- North: 45000
- South: 38000
- East: 52000
- West: 41000

Title it "Regional Sales Q4 2025"
```

## Advanced Features

### Custom Styling (PDF)
Reporter uses professional CSS styling automatically. For custom styles, use the MCP API directly.

### Multi-Section Reports
Reports can have unlimited sections of different types (text, tables, charts, lists).

### Investment Report Template
Specialized template that automatically formats:
- Portfolio holdings table
- Performance metrics
- Sell/buy recommendations
- Summary statistics

## Configuration

Edit `.env` file:

```bash
# Output settings
OUTPUT_DIR=./reports
DEFAULT_FORMAT=pdf

# Server settings
MCP_PORT=8004
AGENTOS_PORT=8000

# Logging
LOG_LEVEL=INFO
```

## Getting Help

```
What formats can you create reports in?
Show me an example of a report with tables and charts
How do I create an investment report?
What's the difference between PDF and PowerPoint reports?
```

## See Also

- [README.md](README.md) - Full documentation
- [INSTALL.md](INSTALL.md) - Detailed installation guide
- [HUB_INTEGRATION.md](HUB_INTEGRATION.md) - Integration with agent hub
- [../egile-mcp-reporter/README.md](../egile-mcp-reporter/README.md) - MCP server docs
