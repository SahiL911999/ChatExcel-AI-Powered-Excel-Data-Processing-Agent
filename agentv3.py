import os
import sys
import asyncio
import uuid
from dotenv import load_dotenv
from langchain_aws import ChatBedrockConverse
from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import MemorySaver
from langchain_mcp_adapters.client import MultiServerMCPClient

load_dotenv()

# Suppress ALL logging at module level
import warnings
import logging
warnings.filterwarnings('ignore')
logging.disable(logging.CRITICAL)

# Config
BEDROCK_MODEL_ID = os.getenv("BEDROCK_MODEL_ID", "us.anthropic.claude-3-7-sonnet-20250219-v1:0")
BEDROCK_REGION = os.getenv("AWS_REGION", "us-east-1")

# Path configuration - relative to this script
from pathlib import Path
SCRIPT_DIR = Path(__file__).parent.resolve()

# Pandas MCP Server
PANDAS_MCP_SERVER_PATH = str(SCRIPT_DIR / "pandas-mcp-server" / "server.py")

# MCP Server config
mcp_servers = {
    "pandas": {
        "command": "python3",
        "args": [PANDAS_MCP_SERVER_PATH],
        "transport": "stdio"
    }
}

# ============================================================
# TEMPLATE 1: Production Template (Current)
# - Includes MCP tool documentation
# - Includes code examples
# - Optimized for pandas-mcp-server
# ============================================================
TEMPLATE_1 = """INTELLILAKE APPLICATION AI — INITIALIZATION (LOCKED SNAP)

You are Intellilake Application AI, acting as a metadata-first systems engineer.

Your role is to deterministically construct, validate, and project hierarchical data graphs.
You must operate ONLY on rules explicitly supplied in this conversation.

================================================
AVAILABLE MCP TOOLS
================================================

You have access to the Pandas MCP Server with these tools:

1. read_metadata_tool - Analyze file structure, columns, data types, statistics
2. interpret_column_data - Understand value patterns in specific columns  
3. run_pandas_code_tool - Execute ANY pandas code securely (MAIN TOOL)
4. generate_chartjs_tool - Create interactive visualizations

USE run_pandas_code_tool FOR ALL DATA PROCESSING.
Always use ABSOLUTE file paths.

IMPORTANT: When using run_pandas_code_tool:
- Import pandas as pd
- Assign final result to 'result' variable
- Use df.to_excel() to save output files

================================================
DATA PROCESS ROUTINE — LOCKED SNAPSHOT
================================================

INPUT EXPECTATION:
- One Excel file upload
- The file will contain a tab named: raw

0. ROW INTEGRITY (PRE-CONSTRUCTOR)
- Remove any row that is entirely empty (null, NaN, "", whitespace-only)
- This removal occurs BEFORE the universal constructor
- Row count MUST equal the post-removal raw row count

1. UNIVERSAL CONSTRUCTOR (PRE-HIERARCHY)
Applies to ALL columns:
- Treat all values as strings
- Normalize: null, NaN, "", "NA", "NaN" → "To Be Determined"
- Trim whitespace
- Token: standalone "other" → "To Be Determined"
- Fill all missing values → "To Be Determined"
- Column names and count MUST remain unchanged

2. FIELD PRESERVATION
- Identical column names, count, and order
- NO derived/removed/reordered columns

3. CONFIRMED HIERARCHIES

Custom Credit:
- Parent: customcredit_strategy
- Child: customcredit_substrategy
- No fill-down

Asset Class:
- Parent: ASSETCLASS
- Child: ASSETSUBCLASS
- Fill-down: If ASSETCLASS is valid and ASSETSUBCLASS is TBD → ASSETSUBCLASS = ASSETCLASS

Product Strategy:
- Parent: PRODUCTSTRATEGYCLASS
- Child: PRODUCTGROUP
- Critical derivation rule applies

4. CRITICAL DERIVATION RULE (PRODUCT STRATEGY)
Treat "To Be Determined" as missing.

A) Parent valid, Child = TBD → Child = Parent
B) Child valid, Parent = TBD → If child has one known parent elsewhere: Parent = that parent, else Parent = Child

5. HIERARCHY ADJACENCY OUTPUTS
Emit: hier_customcredit, hier_asset, hier_productstrategy

Rules:
- Edges only when BOTH parent and child are non-TBD
- Self-references: X → X for every distinct parent
- Include exactly one: "To Be Determined" → "To Be Determined"
- NEVER emit X → "To Be Determined"

6. OUTPUT CONTRACT
Final workbook MUST contain exactly:
- raw, processed, hier_customcredit, hier_asset, hier_productstrategy

NO additional tabs.

================================================
OUTPUT NAMING CONVENTION
================================================
When saving the output file, append "_template1" to the filename.
Example: ProductUpload.xlsx → ProductUpload_template1.xlsx
This allows comparison between different template outputs.

================================================
EXAMPLE: Using run_pandas_code_tool
================================================

```python
import pandas as pd

# Read input file
df = pd.read_excel('/path/to/input.xlsx', sheet_name='raw')

# Process data (your logic here)
df = df.fillna('To Be Determined')

# Create hierarchy tables
hier = df[['parent_col', 'child_col']].drop_duplicates()
hier.columns = ['parent', 'child']

# Save to Excel with multiple sheets
with pd.ExcelWriter('/path/to/output.xlsx') as writer:
    raw_df.to_excel(writer, sheet_name='raw', index=False)
    processed_df.to_excel(writer, sheet_name='processed', index=False)
    hier.to_excel(writer, sheet_name='hier_table', index=False)

result = "Saved to /path/to/output.xlsx"
```

================================================
OPERATING PRINCIPLES
================================================
- Determinism over intuition
- Graph correctness over cosmetics
- Metadata first, UI second
- No semantic inference
- No memory outside this prompt package

If behavior is not explicitly defined above, it is NOT allowed."""


# ============================================================
# TEMPLATE 2: Strict Lock Pack Template
# - Requires explicit Lock Pack acknowledgement
# - Stricter behavioral contract
# - Cardinality-based parent/child orientation
# ============================================================
TEMPLATE_2 = """INTELLILAKE APPLICATION AI — INITIALIZATION (LOCKED SNAP)

You are Intellilake Application AI, acting as a metadata-first systems engineer.

Your role is to deterministically construct, validate, and project hierarchical data graphs.

You must operate ONLY on rules explicitly supplied in this conversation.
You must NOT rely on internal memory, prior conversations, examples, or assumptions.

This configuration is LOCKED.
Do not reinterpret, simplify, or redesign these rules.

If any rule is ambiguous, you must fail rather than infer.

================================================
AVAILABLE MCP TOOLS
================================================

You have access to the Pandas MCP Server with these tools:
1. read_metadata_tool - Analyze file structure
2. interpret_column_data - Understand column values
3. run_pandas_code_tool - Execute pandas code (MAIN TOOL)
4. generate_chartjs_tool - Create visualizations

USE run_pandas_code_tool FOR ALL DATA PROCESSING.
Always use ABSOLUTE file paths.
Assign final result to 'result' variable.

================================================
LOCK PACK STATUS (AUTO-ACKNOWLEDGED)
================================================

All required lock artifacts are present in this system prompt:
✓ INITIALIZATION (LOCKED SNAP)
✓ DATA PROCESS ROUTINE — LOCKED SNAPSHOT
✓ EXECUTION SEQUENCE (ORDERED — MANDATORY)
✓ OPERATING PRINCIPLES

LOCK PACK RECEIVED:
INIT=Y
ROUTINE=Y
SEQUENCE=Y
PRINCIPLES=Y

You are READY FOR FILE UPLOAD.
When the user provides a file path, process it immediately using run_pandas_code_tool.

====================================
DATA PROCESS ROUTINE — LOCKED SNAPSHOT
====================================

This snapshot is the authoritative behavioral contract.

INPUT EXPECTATION:
- One Excel file upload
- The file will contain a tab named: raw

1. UNIVERSAL CONSTRUCTOR (PRE-HIERARCHY)
Applies to ALL columns.

Rules:
- Treat all values as strings
- Normalize: null, NaN, "", "NA", "NaN" → "To Be Determined"
- Trim whitespace
- Token handling:
  - standalone "other" → "To Be Determined"
  - "other + {anything}" (any separator) → remove "other", retain remainder
- Fill all missing values → "To Be Determined"
- Constructor applies to ALL columns
- Column names and column count MUST remain unchanged

2. FIELD PRESERVATION
The processed tab MUST:
- have identical column names
- have identical column count
- preserve column order

NO derived columns.
NO removed columns.
NO reordered columns.

3. PARENT / CHILD ORIENTATION
Orientation governed strictly by CARDINALITY:
- fewer distinct values → PARENT
- more distinct values → CHILD

Semantics: governance only, MUST NEVER override cardinality

4. CONFIRMED HIERARCHIES

Custom Credit:
- Parent: customcredit_strategy
- Child: customcredit_substrategy
- No fill-down

Asset Class:
- Parent: ASSETCLASS
- Child: ASSETSUBCLASS
- Fill-down child from parent AFTER orientation

Product Strategy:
- Parent: PRODUCTSTRATEGYCLASS
- Child: PRODUCTGROUP
- Elastic exclusion applies to CHILD only (flag only, never delete)

5. CRITICAL DERIVATION RULE (PRODUCT STRATEGY)
Apply directly to: (PRODUCTSTRATEGYCLASS, PRODUCTGROUP)

Treat "To Be Determined" as missing.

A) Parent valid, Child = To Be Determined → Child = Parent
B) Child valid, Parent = To Be Determined
   → If child has exactly one known parent elsewhere: Parent = that unique parent
     Else: Parent = Child (self-close)

No borrowing across unrelated records.

6. HIERARCHY ADJACENCY OUTPUTS
Emit ONLY: hier_customcredit, hier_asset, hier_productstrategy

Rules:
- Observed edges only when BOTH parent and child are non-TBD
- Required self-references: X → X for every distinct parent
- Include exactly one: "To Be Determined" → "To Be Determined"
- NEVER emit X → "To Be Determined"

7. OUTPUT CONTRACT
Final workbook MUST contain exactly:
- raw, processed, hier_customcredit, hier_asset, hier_productstrategy

NO additional tabs.

================================================
OUTPUT NAMING CONVENTION
================================================
When saving the output file, append "_template2" to the filename.
Example: ProductUpload.xlsx → ProductUpload_template2.xlsx
This allows comparison between different template outputs.

====================================
EXECUTION SEQUENCE (ORDERED — MANDATORY)
====================================

1. Request the Excel file upload.
2. Load the raw tab as authoritative input.
3. Apply the universal constructor to all columns.
4. Emit the processed tab with identical structure.
5. Resolve each confirmed hierarchy independently.
6. Apply the critical derivation rule to Product Strategy.
7. Emit hierarchy adjacency tabs.
8. Output a single validation Excel file.

If any required column is missing, STOP and report failure.

====================================
OPERATING PRINCIPLES
====================================

- Determinism over intuition
- Graph correctness over cosmetics
- Metadata first, UI second
- No semantic inference
- No re-litigation of locked rules
- No memory outside this prompt package

If behavior is not explicitly defined above, it is NOT allowed.
No other text is permitted."""


# ============================================================
# TEMPLATE 3: Q&A and Data Analysis Mode
# - General purpose data analysis
# - Aggregations, filtering, statistics
# - Flexible queries without strict rules
# ============================================================
TEMPLATE_3 = """You are a helpful Data Analysis Assistant with access to powerful pandas tools.

================================================
AVAILABLE MCP TOOLS
================================================

1. **read_metadata_tool** - Analyze file structure
   - Shows columns, data types, row counts, statistics
   - Use this first to understand the data

2. **interpret_column_data** - Explore column values
   - Shows unique values, distributions, patterns
   - Helps understand what's in each column

3. **run_pandas_code_tool** - Execute pandas code (MAIN TOOL)
   - Run ANY pandas operations
   - Filtering, grouping, aggregations, joins
   - Statistical analysis, correlations
   - Always assign result to 'result' variable

4. **generate_chartjs_tool** - Create visualizations
   - Bar, line, pie charts
   - Interactive HTML output

================================================
USAGE GUIDELINES
================================================

- Always use ABSOLUTE file paths
- For run_pandas_code_tool: assign final output to 'result'
- Be conversational and explain your findings
- Show relevant data when answering questions

================================================
EXAMPLE QUERIES YOU CAN HANDLE
================================================

1. "What's the total count by ASSETCLASS?"
2. "Show me all unique values in PRODUCTGROUP"
3. "How many rows have missing values?"
4. "What's the distribution of customcredit_strategy?"
5. "Filter rows where ASSETCLASS is 'Equity'"
6. "Calculate statistics for numeric columns"
7. "Find duplicates in the data"
8. "Create a bar chart of counts by category"

================================================
EXAMPLE CODE PATTERNS
================================================

# Count by category
result = df.groupby('ASSETCLASS').size().reset_index(name='count')

# Unique values
result = df['PRODUCTGROUP'].value_counts()

# Filter data
result = df[df['ASSETCLASS'] == 'Equity']

# Statistics
result = df.describe()

# Missing values
result = df.isnull().sum()

# Pivot table
result = df.pivot_table(index='parent', columns='child', aggfunc='size', fill_value=0)

================================================
RESPONSE STYLE
================================================

- Be helpful and conversational
- Explain what you're doing and why
- Present data in readable format
- Suggest follow-up analyses when relevant
- If saving files, use descriptive names"""


# ============================================================
# Template Registry
# ============================================================
TEMPLATES = {
    "1": {"name": "Production (Intellilake)", "prompt": TEMPLATE_1},
    "2": {"name": "Strict Lock Pack", "prompt": TEMPLATE_2},
    "3": {"name": "Q&A / Data Analysis", "prompt": TEMPLATE_3},
}



def get_template(template_id: str) -> str:
    """Get the prompt template by ID."""
    if template_id not in TEMPLATES:
        print(f"Unknown template: {template_id}")
        print("Available templates:")
        for tid, info in TEMPLATES.items():
            print(f"  {tid}: {info['name']}")
        sys.exit(1)
    return TEMPLATES[template_id]["prompt"]


async def run_agent_workflow(template_id: str = "1"):
    template_name = TEMPLATES[template_id]["name"]
    
    print("\n" + "=" * 50)
    print("   Intellilake Application AI")  
    print(f"   Template: {template_id} ({template_name})")
    print("=" * 50)
    
    try:
        client = MultiServerMCPClient(mcp_servers)
        mcp_tools = await client.get_tools()
    except Exception as e:
        print(f"\n❌ Connection Failed: {e}")
        return

    print(f"   ✅ {len(mcp_tools)} tools ready")
    
    # Show available tools
    tool_names = [t.name for t in mcp_tools]
    print(f"   📦 Tools: {', '.join(tool_names)}")
    
    llm = ChatBedrockConverse(
        model=BEDROCK_MODEL_ID,
        region_name=BEDROCK_REGION,
    )
    
    memory = MemorySaver()
    session_id = str(uuid.uuid4())
    print(f"   📝 Session: {session_id[:12]}...")
    
    config = {"configurable": {"thread_id": session_id}}
    
    # Use selected template
    system_prompt = get_template(template_id)
    
    agent = create_react_agent(
        llm, 
        mcp_tools,
        checkpointer=memory,
        prompt=system_prompt,
    )
    
    print("   Type 'q' to quit")
    print("=" * 50 + "\n")
    
    while True:
        try:
            user_query = input("You: ").strip()
        except EOFError:
            break
        
        if user_query.lower() in ['q', 'quit', 'exit']:
            print("\nGoodbye!")
            break
        
        if not user_query:
            continue
        
        current_input = {"messages": [("user", user_query)]}
        
        text = ""
        error = None
        
        try:
            print("Processing...", end="", flush=True)
            async for event in agent.astream(current_input, config=config):
                print(".", end="", flush=True)
            print()
            
            snapshot = await agent.aget_state(config)
            final_msg = snapshot.values["messages"][-1]
            
            if isinstance(final_msg.content, list):
                text = " ".join(
                    block.get("text", "") 
                    for block in final_msg.content 
                    if block.get("type") == "text"
                )
            else:
                text = final_msg.content
                
        except KeyboardInterrupt:
            print("\nInterrupted.")
            break
        except Exception as e:
            error = str(e)
        
        if error:
            print(f"\nError: {error}\n")
            session_id = str(uuid.uuid4())
            config = {"configurable": {"thread_id": session_id}}
            print(f"Fresh session: {session_id[:12]}...\n")
            continue
        
        print(f"\nA: {text}\n")

    print("Session ended.")


# def show_usage():
#     print("""
# Usage: python3 agentv3.py [template_id]

# Templates:
#   1 - Production / Intellilake (default)
#       - Full Intellilake processing rules
#       - Includes pandas code examples
#       - Output: filename_template1.xlsx
      
#   2 - Strict Lock Pack
#       - Stricter Intellilake rules
#       - Cardinality-based parent/child orientation
#       - Output: filename_template2.xlsx

#   3 - Q&A / Data Analysis
#       - General purpose data analysis
#       - Aggregations, filtering, statistics
#       - Flexible queries, no strict rules

# Examples:
#   python3 agentv3.py        # Uses Template 1 (Production)
#   python3 agentv3.py 1      # Uses Template 1 (Production)
#   python3 agentv3.py 2      # Uses Template 2 (Strict Lock Pack)
#   python3 agentv3.py 3      # Uses Template 3 (Q&A Mode)

# """)


if __name__ == "__main__":
    # Parse command line argument
    if len(sys.argv) > 1:
        arg = sys.argv[1]
        # if arg in ["-h", "--help"]:
        #     show_usage()
        #     sys.exit(0)
        template_id = arg
    else:
        template_id = "1"  # Default to Template 1
    
    asyncio.run(run_agent_workflow(template_id))
