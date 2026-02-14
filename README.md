# 💬 ChatExcel — AI-Powered Excel Data Processing Agent

[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![LangGraph](https://img.shields.io/badge/LangGraph-ReAct_Agent-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)](https://langchain-ai.github.io/langgraph/)
[![AWS Bedrock](https://img.shields.io/badge/AWS_Bedrock-Claude_3.7-FF9900?style=for-the-badge&logo=amazon-aws&logoColor=white)](https://aws.amazon.com/bedrock/)
[![MCP Protocol](https://img.shields.io/badge/MCP-Model_Context_Protocol-8A2BE2?style=for-the-badge)](https://modelcontextprotocol.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-22C55E?style=for-the-badge)](LICENSE)

**An intelligent, conversational agent that transforms how you interact with Excel & CSV data — powered by LLMs, Model Context Protocol, and secure sandboxed pandas execution.**

[🚀 Quick Start](#-quick-start) •
[🏗️ Architecture](#️-architecture) •
[🧰 MCP Tools](#-mcp-tools) •
[📋 Templates](#-operational-templates) •
[🔒 Security](#-security) •
[📊 Visualization](#-visualization)

---

## 📌 Overview

**ChatExcel** is a production-grade AI agent that lets you **chat with your Excel and CSV files** using natural language. Instead of writing pandas code manually, you simply describe what you need — the agent reads your data, processes it deterministically, builds hierarchical data graphs, and produces validated output workbooks.

Under the hood, it combines:

| Component             | Technology                      | Purpose                                    |
| :-------------------- | :------------------------------ | :----------------------------------------- |
| 🧠 **LLM Engine**      | AWS Bedrock (Claude 3.7 Sonnet) | Natural language understanding & reasoning |
| 🔗 **Agent Framework** | LangGraph ReAct Agent           | Tool orchestration & multi-step planning   |
| 🛠️ **Tool Protocol**   | Model Context Protocol (MCP)    | Standardized LLM-to-tool communication     |
| 🐼 **Data Engine**     | Pandas MCP Server (custom)      | Secure data processing & chart generation  |
| 💾 **Memory**          | LangGraph MemorySaver           | Conversation persistence across turns      |

---

## ✨ Key Features

| Feature                          | Description                                                   |
| :------------------------------- | :------------------------------------------------------------ |
| 💬 **Natural Language Queries**   | Ask questions about your data in plain English                |
| 📂 **Multi-Format Support**       | Excel (`.xlsx`, `.xls`) and CSV (`.csv`) files                |
| 🔄 **Hierarchical Data Graphs**   | Automatic parent-child relationship discovery & validation    |
| 🧹 **Universal Data Constructor** | Deterministic normalization (nulls, trimming, token handling) |
| 📊 **Interactive Visualizations** | Auto-generated Chart.js bar, pie, and line charts             |
| 🔒 **Sandboxed Execution**        | Security-blacklisted pandas code execution environment        |
| 📋 **3 Operational Templates**    | Production, Strict Lock Pack, and Q&A modes                   |
| 🧪 **Comprehensive Test Suite**   | Unit, integration, and visualization tests                    |
| 📝 **Rotating File Logs**         | Structured logging with memory usage monitoring               |
| ⚙️ **Env-Driven Configuration**   | Every setting configurable via environment variables          |

---

## 🏗️ Architecture

### System Architecture Diagram

![System Architecture](assets/architecture_diagram.png)

### Data Processing Pipeline

![Data Processing Pipeline](assets/pipeline_diagram.png)

**Pipeline Steps:**

1. **📂 Excel Upload** — Input `.xlsx` or `.csv` file with a `raw` tab
2. **🔍 Read Metadata** — Analyze file structure, columns, data types
3. **🧹 Universal Constructor** — Normalize all columns (nulls to "To Be Determined", trim, token handling)
4. **✅ Field Preservation** — Verify identical column names, count, and order
5. **🌳 Hierarchy Resolution** — Resolve parent-child relationships for 3 hierarchies
6. **🔗 Critical Derivation** — Apply Product Strategy derivation rules
7. **📊 Adjacency Outputs** — Generate hierarchy adjacency tabs
8. **📗 Output Workbook** — 5-tab Excel file: `raw`, `processed`, `hier_customcredit`, `hier_asset`, `hier_productstrategy`

---

## 📁 Project Structure

```
ChatExcel/
|-- agentv3.py                        # Main AI agent (LangGraph + Bedrock + MCP)
|-- combined_prompt_rev1.txt           # Lock-pack prompt specification
|-- .env                               # Environment variables (API keys, config)
|-- .gitignore
|
|-- pandas-mcp-server/                 # Custom MCP server for pandas operations
    |-- server.py                      # FastMCP server with 4 registered tools
    |-- cli.py                         # CLI interface (interactive + command-line)
    |-- pyproject.toml                 # Package configuration & dependencies
    |-- requirements.txt               # Python dependencies
    |-- pytest.ini                      # Test configuration
    |-- LICENSE                         # MIT License
    |
    |-- core/                           # Core processing engine
    |   |-- config.py                   # Environment-driven configuration
    |   |-- metadata.py                 # Excel/CSV metadata extraction
    |   |-- execution.py                # Sandboxed pandas code execution
    |   |-- visualization.py            # Chart.js visualization dispatcher
    |   |-- column_interpretation.py    # Column value analysis & statistics
    |   |-- validation.py               # Input validation (paths, columns, code)
    |   |-- error_handling.py           # Standardized error response system
    |   |-- data_types.py               # Pandas dtype to descriptive type mapping
    |   |
    |   |-- chart_generators/           # Chart generation engine
    |       |-- base.py                 # Abstract base chart generator
    |       |-- bar.py                  # Bar chart generator
    |       |-- line.py                 # Line chart generator
    |       |-- pie.py                  # Pie chart generator
    |       |-- templates/              # Chart.js HTML templates
    |           |-- bar_template.html
    |           |-- line_template.html
    |           |-- pie_template.html
    |
    |-- tests/                          # Test suite
    |   |-- test_config.py
    |   |-- test_execution.py
    |   |-- test_metadata.py
    |   |-- test_validation.py
    |   |-- test_error_handling.py
    |   |-- test_visualization.py
    |   |-- test_integration.py
    |
    |-- charts/                         # Generated chart output directory
    |-- logs/                           # Rotating log files
```

---

## 🚀 Quick Start

### Prerequisites

| Requirement       | Version                           |
| :---------------- | :-------------------------------- |
| 🐍 Python          | 3.10 or higher                    |
| ☁️ AWS Account     | With Bedrock access enabled       |
| 🔑 AWS Credentials | Configured via CLI or environment |

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/SahiL911999/ChatExcel-AI-Powered-Excel-Data-Processing-Agent.git
cd ChatExcel-AI-Powered-Excel-Data-Processing-Agent
```

### 2️⃣ Install Dependencies

```bash
pip install -r pandas-mcp-server/requirements.txt
pip install langchain-aws langgraph langchain-mcp-adapters python-dotenv
```

### 3️⃣ Configure Environment

Create a `.env` file in the project root:

```env
# AWS Configuration (Required)
AWS_REGION=us-east-1
# AWS_ACCESS_KEY_ID=your_access_key
# AWS_SECRET_ACCESS_KEY=your_secret_key

# Optional: Override default model
# BEDROCK_MODEL_ID=us.anthropic.claude-3-7-sonnet-20250219-v1:0
```

### 4️⃣ Run the Agent

```bash
# Template 1: Production / Intellilake (default)
python agentv3.py

# Template 2: Strict Lock Pack
python agentv3.py 2

# Template 3: Q&A / Data Analysis
python agentv3.py 3
```

---

## 📋 Operational Templates

ChatExcel provides **3 specialized operational modes**, each tailored for different use cases:

### Template Comparison

| Feature                 |       🏭 Template 1       |        🔒 Template 2         |      💬 Template 3       |
| :---------------------- | :----------------------: | :-------------------------: | :---------------------: |
| **Name**                |        Production        |      Strict Lock Pack       |   Q&A / Data Analysis   |
| **Use Case**            | Standard data processing | Strict compliance workflows | Ad-hoc data exploration |
| **Hierarchy Rules**     |           Full           |     Full + Cardinality      |          None           |
| **Code Examples**       |         Included         |      Fail-on-ambiguity      |        Included         |
| **Output Naming**       |    `_template1.xlsx`     |      `_template2.xlsx`      |      User-defined       |
| **Behavioral Contract** |      Deterministic       |       Locked & Strict       |        Flexible         |
| **Semantic Inference**  |         Blocked          |           Blocked           |         Allowed         |

### 🏭 Template 1 — Production (Intellilake)

The default mode for deterministic Excel data processing with hierarchy construction:

```
python agentv3.py 1
```

- Processes the `raw` tab from uploaded Excel files
- Applies the **Universal Constructor** (normalization pipeline)
- Resolves 3 hierarchies: Custom Credit, Asset Class, Product Strategy
- Outputs a 5-tab workbook: `raw`, `processed`, `hier_customcredit`, `hier_asset`, `hier_productstrategy`

### 🔒 Template 2 — Strict Lock Pack

Maximum strictness for compliance-critical workflows:

```
python agentv3.py 2
```

- Requires all 4 lock artifacts before processing begins
- Parent/child orientation strictly governed by **cardinality** (not semantics)
- Fails immediately on any ambiguous rule — **never infers**
- Elastic exclusion flags on child columns (never deletes)

### 💬 Template 3 — Q&A / Data Analysis

Flexible, conversational data exploration:

```
python agentv3.py 3
```

- No rigid rules — ask anything about your data
- Supports aggregations, filtering, statistics, pivot tables
- Generates interactive charts on demand
- Suggests follow-up analyses

---

## 🧰 MCP Tools

The Pandas MCP Server exposes **4 tools** via the Model Context Protocol:

### 🔍 `read_metadata_tool`

> Analyzes file structure, columns, data types, and statistics.

```
Input:  file_path (absolute path to .xlsx / .csv)
Output: Sheet names, row/column counts, column types, null stats, warnings
```

**Use Cases:** Initial data exploration, schema understanding, quality assessment.

---

### 📊 `interpret_column_data`

> Explores unique values, distributions, and patterns in specific columns.

```
Input:  file_path, column_names (list), sheet_name (optional)
Output: Unique values with counts, data types, null counts, interpretations
```

**Best for:** Categorical fields, code fields ("A", "B", "C"), abbreviation decoding.

---

### ⚡ `run_pandas_code_tool`

> Executes arbitrary pandas code in a **secure sandbox** with blacklist enforcement.

```
Input:  code (Python string with pandas operations)
Output: Execution result (DataFrames, Series, dicts, strings)
```

**Security:** Blocks `os.*`, `sys.*`, `subprocess.*`, `exec()`, `eval()`, network calls, and DOM access.

---

### 📈 `generate_chartjs_tool`

> Creates interactive Chart.js visualizations from structured data.

```
Input:  data (MCP-structured dict), chart_types, title, options
Output: Interactive HTML file with Chart.js rendering
```

**Chart Types:** `bar`, `line`, `pie` — with customizable titles, axis ranges, and bar widths.

---

### Adjacency Output Rules

| Rule              | Description                                          |
| :---------------- | :--------------------------------------------------- |
| ✅ Observed edges  | Only when **both** parent and child are non-TBD      |
| 🔄 Self-references | X to X for every distinct parent                     |
| 🏷️ TBD self-edge   | Exactly one "To Be Determined" to "To Be Determined" |
| ❌ Never emit      | X to "To Be Determined" is **forbidden**             |

---

## 🔒 Security

### Code Execution Sandbox

The `run_pandas_code_tool` enforces a multi-layer security model:

| Layer               | Mechanism             | Details                                                       |
| :------------------ | :-------------------- | :------------------------------------------------------------ |
| 🚫 **Blacklist**     | String-match blocking | `os.*`, `sys.*`, `subprocess.*`, `exec()`, `eval()`, `open()` |
| 🌐 **Network Block** | Prevents remote calls | `fetch()`, `XMLHttpRequest`, `javascript:`                    |
| 🖥️ **DOM Block**     | No browser access     | `document.*`, `window.*`, `script`                            |
| ✅ **Syntax Check**  | Pre-compilation       | Code is compiled before execution                             |
| 📏 **Size Limit**    | 100KB max             | Prevents abuse via large code payloads                        |
| 🔧 **Configurable**  | Env variable driven   | Extend blacklist via `PANDAS_MCP_BLACKLIST`                   |

### Input Validation

| Validator               | Checks                                                        |
| :---------------------- | :------------------------------------------------------------ |
| `validate_file_path`    | Path traversal, extension whitelist, file existence, MAX_PATH |
| `validate_column_names` | SQL injection patterns, shell metacharacters, max length      |
| `validate_sheet_name`   | Excel constraints (31-char limit, invalid chars)              |
| `validate_pandas_code`  | Syntax correctness, size limits                               |

---

## 📊 Visualization

ChatExcel generates **interactive Chart.js visualizations** saved as standalone HTML files:

| Chart Type   | Generator Class      | Template File        |
| :----------- | :------------------- | :------------------- |
| 📊 Bar Chart  | `BarChartGenerator`  | `bar_template.html`  |
| 📈 Line Chart | `LineChartGenerator` | `line_template.html` |
| 🥧 Pie Chart  | `PieChartGenerator`  | `pie_template.html`  |

**Features:**
- 🎨 Beautiful default color palette with transparency
- 📐 Customizable axis ranges and bar widths
- 🏷️ Dynamic title injection
- 💾 Auto-saved to `charts/` directory with timestamps
- 🌐 Opens in any browser — no server needed

---

## ⚙️ Configuration

All settings are configurable via environment variables:

| Variable                              | Default                                        | Description                          |
| :------------------------------------ | :--------------------------------------------- | :----------------------------------- |
| `BEDROCK_MODEL_ID`                    | `us.anthropic.claude-3-7-sonnet-20250219-v1:0` | AWS Bedrock model ID                 |
| `AWS_REGION`                          | `us-east-1`                                    | AWS region for Bedrock               |
| `PANDAS_MCP_MAX_FILE_SIZE`            | `100MB`                                        | Maximum file size for processing     |
| `PANDAS_MCP_LOG_LEVEL`                | `INFO`                                         | Logging verbosity                    |
| `PANDAS_MCP_LOG_FILE`                 | `logs/mcp_server.log`                          | Log file path                        |
| `PANDAS_MCP_LOG_MAX_BYTES`            | `5MB`                                          | Max log file size before rotation    |
| `PANDAS_MCP_ENABLE_CONSOLE_LOG`       | `false`                                        | Console output (clean UI by default) |
| `PANDAS_MCP_ENABLE_MEMORY_MONITORING` | `true`                                         | Track memory usage                   |
| `PANDAS_MCP_MEMORY_WARNING_THRESHOLD` | `500MB`                                        | Memory warning level                 |
| `PANDAS_MCP_ENABLE_CHART_GENERATION`  | `true`                                         | Enable/disable chart tools           |
| `PANDAS_MCP_ENABLE_CODE_EXECUTION`    | `true`                                         | Enable/disable code execution        |
| `PANDAS_MCP_BLACKLIST`                | *(see list)*                                   | Comma-separated forbidden operations |

---

## 🧪 Testing

The project includes a comprehensive test suite:

```bash
# Run all tests
cd pandas-mcp-server
pytest

# Run with coverage
pytest --cov=core --cov-report=html

# Run specific test categories
pytest tests/test_validation.py       # Input validation tests
pytest tests/test_execution.py        # Code execution tests
pytest tests/test_metadata.py         # Metadata extraction tests
pytest tests/test_visualization.py    # Chart generation tests
pytest tests/test_error_handling.py   # Error handling tests
pytest tests/test_config.py           # Configuration tests
pytest tests/test_integration.py      # End-to-end integration tests
```

### Test Coverage

| Module              | Test File                | Focus Areas                                      |
| :------------------ | :----------------------- | :----------------------------------------------- |
| `config.py`         | `test_config.py`         | Env parsing, defaults, feature flags             |
| `execution.py`      | `test_execution.py`      | Code sandbox, blacklist, result handling         |
| `metadata.py`       | `test_metadata.py`       | Excel/CSV parsing, column analysis               |
| `validation.py`     | `test_validation.py`     | Path security, SQL injection, sheet validation   |
| `visualization.py`  | `test_visualization.py`  | Chart generation, template rendering             |
| `error_handling.py` | `test_error_handling.py` | Error types, response format, exception handling |
| *(Full pipeline)*   | `test_integration.py`    | End-to-end tool execution workflows              |

---

## 🔧 CLI Usage

The Pandas MCP Server includes a standalone CLI tool for direct operations:

```bash
# Interactive mode
python pandas-mcp-server/cli.py

# Read file metadata
python pandas-mcp-server/cli.py metadata data.xlsx

# Execute pandas script
python pandas-mcp-server/cli.py execute script.py

# Generate chart
python pandas-mcp-server/cli.py chart data.json --type bar --title "Sales Data"

# Save output to file
python pandas-mcp-server/cli.py metadata data.xlsx -o output.json
```

---

## 🛠️ Tech Stack

| Category                 | Technologies                             |
| :----------------------- | :--------------------------------------- |
| 🐍 **Language**           | Python 3.10+                             |
| 🧠 **LLM**                | AWS Bedrock — Claude 3.7 Sonnet          |
| 🔗 **Agent Framework**    | LangGraph (ReAct Agent pattern)          |
| 🛠️ **Tool Protocol**      | Model Context Protocol (MCP) via FastMCP |
| 🐼 **Data Processing**    | Pandas, OpenPyXL                         |
| 📊 **Visualization**      | Chart.js (via HTML templates)            |
| 🔑 **Encoding Detection** | chardet                                  |
| 📈 **System Monitoring**  | psutil                                   |
| 🧪 **Testing**            | pytest, pytest-cov, pytest-asyncio       |
| 📦 **Build System**       | setuptools, pyproject.toml               |

---

## 📝 License

This project is licensed under the **MIT License** — see the [LICENSE](pandas-mcp-server/LICENSE) file for details.

---

## 🙏 Acknowledgments

- [LangChain](https://langchain.com/) & [LangGraph](https://langchain-ai.github.io/langgraph/) — for the powerful agent orchestration framework
- [AWS Bedrock](https://aws.amazon.com/bedrock/) — for providing access to Claude LLMs
- [Model Context Protocol](https://modelcontextprotocol.io/) — for standardizing LLM-tool communication
- [Pandas MCP Server](https://github.com/marlonluo2018/pandas-mcp-server) — the upstream MCP server adapted for this project
- [Chart.js](https://www.chartjs.org/) — for beautiful, interactive data visualizations

---

## 👨‍💻 Author

**Sahil Ranmbail**

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/SahiL911999/)

---

*Built with ❤️ and ☕ — Turning spreadsheets into conversations.*
