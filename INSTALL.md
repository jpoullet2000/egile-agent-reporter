# Egile Reporter System - Installation & Setup Guide

Complete guide for installing and configuring the Egile Reporter system (MCP server + Agent).

## Quick Start

### Option A: Automated Installation (Recommended)

**Windows**:
```powershell
cd C:\Users\jeanb\OneDrive\Documents\projects\egile-agent-reporter
.\install.bat
```

**Linux/Mac**:
```bash
cd ~/projects/egile-agent-reporter
chmod +x install.sh
./install.sh
```

This will automatically:
- Install egile-mcp-reporter
- Install egile-agent-reporter
- Show instructions for additional dependencies

### Option B: Manual Installation

```powershell
# Terminal 1: Install MCP server
cd C:\Users\jeanb\OneDrive\Documents\projects\egile-mcp-reporter
pip install -e .

# Terminal 2: Install Agent
cd C:\Users\jeanb\OneDrive\Documents\projects\egile-agent-reporter
pip install -e .
```

### 2. Install System Dependencies

The reporter uses WeasyPrint for PDF generation, which requires GTK3. On Windows:

```powershell
# Download GTK3 installer from:
# https://github.com/tschoonj/GTK-for-Windows-Runtime-Environment-Installer/releases

# Or use Chocolatey:
choco install gtk-runtime
```

For other platforms, see [WeasyPrint installation docs](https://doc.courtbouillon.org/weasyprint/stable/first_steps.html#installation).

### 3. Configure Environment

```powershell
# Copy example env files
cd C:\Users\jeanb\OneDrive\Documents\projects\egile-mcp-reporter
copy .env.example .env

cd C:\Users\jeanb\OneDrive\Documents\projects\egile-agent-reporter
copy .env.example .env
```

Edit `.env` files:
```bash
# In egile-mcp-reporter/.env
OUTPUT_DIR=./reports
DEFAULT_FORMAT=pdf

# In egile-agent-reporter/.env
XAI_API_KEY=your_key_here
MCP_PORT=8004
OUTPUT_DIR=./reports
```

### 4. Test MCP Server

```powershell
cd C:\Users\jeanb\OneDrive\Documents\projects\egile-mcp-reporter
python example.py
```

This will create sample reports in `reports/` directory.

### 5. Add to Agent Hub

Edit `egile-agent-hub/agents.yaml`:

```yaml
agents:
  - name: reporter
    description: "Creates professional reports in PDF, PowerPoint, HTML formats"
    plugin_type: reporter
    mcp_port: 8004
    instructions:
      - "You are a professional report generator."
      - "Create reports in PDF, PowerPoint, HTML, or Markdown."
      - "Use create_investment_report for portfolio data."
```

### 6. Start Agent Hub

**Windows**:
```powershell
cd C:\Users\jeanb\OneDrive\Documents\projects\egile-agent-hub
agent-hub
```

**Or use the start script**:
```powershell
cd C:\Users\jeanb\OneDrive\Documents\projects\egile-agent-reporter
.\start.bat
```

**Linux/Mac**:
```bash
cd ~/projects/egile-agent-hub
agent-hub
```

**Or use the start script**:
```bash
cd ~/projects/egile-agent-reporter
./start.sh
```

## Usage Examples

### Via Agent Hub

```
User: "Create a PDF report for my investment portfolio"
Hub: [Uses reporter agent to generate professional PDF]

User: "Convert this markdown to PowerPoint"
Hub: [Generates presentation]
```

### From Investment Agent

The investment agent now has `generate_professional_report` tool:

```
User: "Create a professional PDF report of my portfolio"
Investment Agent: [Calls reporter agent, generates PDF]
```

### Direct Python Usage

```python
from egile_mcp_reporter.report_service import ReportService

service = ReportService()

# Create PDF report
service.create_report(
    title="My Report",
    sections=[
        {"type": "text", "title": "Overview", "content": "..."},
        {"type": "table", "data": [...], "columns": [...]}
    ],
    format="pdf"
)
```

## Scheduler Integration

Update `egile-agent-scheduler` to use reporter for better PDFs:

```yaml
# In scheduler config
jobs:
  - name: "weekly_investment_report"
    schedule: "0 9 * * MON"
    agent: "investment"
    task: "Create professional PDF report of portfolio performance"
    output:
      type: "pdf"
      path: "output/investments"
      use_reporter: true  # Use reporter agent instead of basic PDF
```

## Report Formats

| Format | Use Case | Quality | Features |
|--------|----------|---------|----------|
| **PDF** | Print, email, archival | ⭐⭐⭐⭐⭐ | Tables, styling, professional layout |
| **PowerPoint** | Presentations | ⭐⭐⭐⭐⭐ | Slides, charts, speaker notes |
| **HTML** | Web viewing, sharing | ⭐⭐⭐⭐ | Interactive, responsive |
| **Markdown** | Editing, version control | ⭐⭐⭐ | Simple, portable |

## Troubleshooting

### WeasyPrint not working on Windows

```powershell
# Install GTK3 via Chocolatey
choco install gtk-runtime

# Or download installer:
# https://github.com/tschoonj/GTK-for-Windows-Runtime-Environment-Installer
```

### Plotly charts not rendering

```powershell
pip install kaleido
```

### MCP server not starting

```powershell
# Check port availability
netstat -ano | findstr :8004

# Use different port if needed
$env:MCP_PORT = "8005"
```

### Import errors

```powershell
# Reinstall in development mode
pip install -e . --force-reinstall --no-deps
```

## Architecture

```
┌─────────────────────────┐
│  egile-agent-hub        │
│  (Orchestrator)         │
└───────────┬─────────────┘
            │
    ┌───────┴────────┐
    │                │
┌───▼────────┐  ┌───▼────────┐
│ Investment │  │  Reporter  │
│   Agent    │  │   Agent    │
└───┬────────┘  └───┬────────┘
    │               │
    │          ┌────▼─────────┐
    │          │ egile-mcp-   │
    │          │  reporter    │
    │          │              │
    │          │ - PDF Gen    │
    │          │ - PPTX Gen   │
    │          │ - Charts     │
    │          └──────────────┘
    │
┌───▼────────┐
│ egile-mcp- │
│ investment │
└────────────┘
```

## Benefits of Using Reporter

### Before (Basic ReportLab PDF):
- ❌ Poor formatting
- ❌ No styling
- ❌ Limited table support
- ❌ No charts
- ❌ Hard to read

### After (Reporter with WeasyPrint):
- ✅ Professional formatting
- ✅ CSS styling
- ✅ Beautiful tables
- ✅ Charts and graphs
- ✅ Multiple formats
- ✅ Reusable across agents

## Next Steps

1. **Test the example**: Run `example.py` to see report generation
2. **Integrate with scheduler**: Update scheduler config to use reporter
3. **Create custom templates**: Add templates in `egile-mcp-reporter/src/egile_mcp_reporter/templates/`
4. **Add more visualizations**: Extend `chart_service.py` with new chart types

## Support

- **Issues**: Check logs in terminal output
- **Docs**: See README files in each project
- **Examples**: Check `example.py` and test files

---

**Created**: January 14, 2026  
**Version**: 0.1.0
