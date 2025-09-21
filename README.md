# Python AI Agent with LlamaIndex

A sophisticated AI agent system built with LlamaIndex that processes local data sources and provides intelligent responses while maintaining strict data source transparency.

## 🎯 Overview

This project implements a **ReActAgent** (Reasoning + Acting) using LlamaIndex that can:

- Query population data from CSV files
- Search through PDF documents using vector indexing
- Save and retrieve notes from local storage
- Maintain strict separation between local data and external knowledge

## 🏗️ Architecture

### Core Components

```
src/
├── main.py           # Main agent orchestration
├── prompts.py        # System prompts and instructions
├── note_engine.py    # Local note storage functionality
├── pdf.py           # PDF processing and vector indexing
├── download_kaggle_data.py  # Data downloading utilities
└── canada/          # Vector store indices for Canada PDF
```

## 🧠 How LlamaIndex Works in This Project

### 1. **ReActAgent (Reasoning + Acting)**

The `ReActAgent` is LlamaIndex's implementation of the ReAct pattern:

```python
agent = ReActAgent(tools=tools, llm=llm, verbose=True, system_prompt=context)
```

**ReAct Cycle:**

1. **Thought**: Agent analyzes the user query
2. **Action**: Decides which tool to use
3. **Observation**: Processes tool output
4. **Repeat**: Until query is fully answered

### 2. **Tool System**

The agent has access to three specialized tools:

#### A. Population Data Tool (CSV Processing)

```python
population_query_engine = PandasQueryEngine(
    df=population_df,
    verbose=True,
    instruction_str=instruction_str
)
```

- **Technology**: `PandasQueryEngine` from `llama-index-experimental`
- **Function**: Converts natural language to pandas queries
- **Data Source**: `WorldPopulation2023.csv` (234 countries)
- **Example**: "What's Canada's population?" → `df[df['Country'] == 'Canada']['Population2023'].values[0]`

#### B. PDF Document Tool (Vector Search)

```python
canada_index = VectorStoreIndex.from_documents(docs, show_progress=True)
canada_engine = canada_index.as_query_engine()
```

- **Technology**: Vector embeddings + semantic search
- **Process**:
  1. PDF text is chunked into segments
  2. Each chunk gets an embedding vector (using OpenAI embeddings)
  3. Vectors stored in local index files
  4. User queries are embedded and matched against stored vectors
- **Data Source**: `Canada.pdf` (Wikipedia content)
- **Storage**: Local vector store in `src/canada/` directory

#### C. Note Storage Tool (Local File System)

```python
note_engine = FunctionTool.from_defaults(
    fn=save_note,
    name='note_saver',
    description='LOCAL STORAGE: Save text notes to local file system'
)
```

- **Technology**: Simple file I/O wrapped as LlamaIndex tool
- **Function**: Appends notes to `data/notes.txt`

### 3. **LLM Integration**

```python
llm = OpenAI(model="gpt-4o-mini")
```

- **Model**: GPT-4o-mini for reasoning and tool selection
- **Role**: Orchestrates tool usage, doesn't provide direct answers
- **Constraint**: System prompt prevents using built-in knowledge

## 🔄 Agent Workflow

### Step-by-Step Process

1. **User Input**: Query received (e.g., "What's the population of Italy?")

2. **Agent Reasoning**:

   ```
   Thought: User wants population data. I should use the population_data tool.
   ```

3. **Tool Selection**:

   ```
   Action: population_data
   Action Input: {"input": "Italy population"}
   ```

4. **Tool Execution**:

   - PandasQueryEngine converts query to: `df[df['Country'] == 'Italy']['Population2023'].values[0]`
   - Executes against CSV data
   - Returns: `59,109,668`

5. **Response Generation**:
   ```
   Observation: Italy's population is 59,109,668
   Final Answer: Based on my local population data (2023 CSV), Italy's population is 59,109,668.
   ```

## 🚀 Setup and Installation

### Prerequisites

- Python 3.9+
- OpenAI API key
- Virtual environment (recommended)

### Installation

1. **Clone and setup environment**:

   ```bash
   cd py_agent_ai
   python -m venv ai
   source ai/bin/activate  # On Windows: ai\Scripts\activate
   ```

2. **Install dependencies**:

   ```bash
   pip install llama-index llama-index-experimental pandas python-dotenv openai
   ```

3. **Set up environment variables**:

   ```bash
   # Create .env file
   echo "OPENAI_API_KEY=your_openai_api_key_here" > .env
   ```

4. **Prepare data**:

   ```bash
   # Download population data (optional - script can do this)
   python src/download_kaggle_data.py --path data/

   # Ensure Canada.pdf is in data/ directory
   ```

### Running the Agent

```bash
source ai/bin/activate
python src/main.py
```

## 💡 Usage Examples

### Population Queries

```
User: What's the population of Japan?
Agent: [Uses population_data tool]
Response: Based on my local population data (2023 CSV), Japan's population is 124,516,650.
```

### Canada-Specific Questions

```
User: Tell me about Canada's geography
Agent: [Uses canada_data tool - searches PDF]
Response: Based on my local Canada documentation, Canada is the world's second-largest country by land area...
```

### Note-Taking

```
User: Save a note that Canada has the longest coastline
Agent: [Uses note_saver tool]
Response: Note saved to local storage.
```

### Data Source Transparency

```
User: What's the population of Mars?
Agent: I don't have that information in my local data sources. I can only access:
- Population data for Earth countries (2023 CSV)
- Canada information (local PDF)
- Note storage (local files)
```

## 🔧 Key Features

### 1. **Strict Data Source Control**

- Agent ONLY uses provided tools
- No external knowledge from LLM training data
- Clear source attribution in all responses

### 2. **Vector Search Intelligence**

- PDF content indexed using embeddings
- Semantic search capabilities
- Persistent storage for fast retrieval

### 3. **Pandas Query Generation**

- Natural language → SQL-like pandas operations
- Handles complex data filtering and aggregation
- Verbose output shows generated code

### 4. **Development-Friendly**

- Extensive debug output (`verbose=True`)
- Tool execution visibility
- Clear error messages

## 📁 Data Sources

### Population Data

- **File**: `data/WorldPopulation2023.csv`
- **Source**: Kaggle (joebeachcapital/world-population-by-country-2023)
- **Records**: 234 countries
- **Fields**: Country, Population2023, Area, Density, etc.

### Canada Information

- **File**: `data/Canada.pdf`
- **Source**: Wikipedia content
- **Processed**: Vector embeddings stored in `src/canada/`
- **Index Files**:
  - `default__vector_store.json`
  - `docstore.json`
  - `graph_store.json`
  - `index_store.json`

### Notes Storage

- **File**: `data/notes.txt`
- **Format**: Plain text, append-only
- **Persistence**: Local file system

## 🛠️ Configuration

### System Prompts (`src/prompts.py`)

The agent behavior is controlled by strict system prompts:

```python
context = """You are a LOCAL DATA ASSISTANT. You must ONLY use the provided tools to answer questions.

STRICT RULES:
1. NEVER answer questions using your built-in knowledge
2. ALWAYS use the available tools for ANY data queries
3. If a tool doesn't have the requested information, say "I don't have that information in my local data sources"
4. ALWAYS specify which tool/data source you used in your response
"""
```

### Tool Descriptions

Tools are configured with compelling descriptions to ensure usage:

```python
"REQUIRED for population queries: Local CSV data with 2023 world population statistics for all countries."
```

## 🔍 Debugging and Monitoring

### Verbose Output

With `verbose=True`, you can see:

- Agent thought processes
- Tool selection reasoning
- Actual tool inputs/outputs
- Generated pandas code
- Vector search results

### Debug Prints

The code includes strategic print statements:

```python
print('TOOLS_SETUP_START')
print('AGENT_SETUP')
print('MAIN')
```

## 🚨 Troubleshooting

### Common Issues

1. **Script hangs on startup**:

   - Missing OpenAI API key
   - Add to `.env` file: `OPENAI_API_KEY=your_key`

2. **Import errors**:

   - Activate virtual environment: `source ai/bin/activate`
   - Install missing packages: `pip install llama-index-experimental`

3. **Agent uses external knowledge**:

   - Check system prompt is being applied
   - Verify tool descriptions are compelling
   - Review verbose output for tool usage

4. **Vector index issues**:
   - Delete `src/canada/` directory to rebuild
   - Ensure `Canada.pdf` exists in `data/`

## 🎯 Best Practices

### For Users

- Be specific in queries to get better tool selection
- Ask for source information to verify data origin
- Use note-taking for important findings

### For Developers

- Always use `verbose=True` during development
- Monitor tool usage patterns
- Update system prompts to improve tool selection
- Add new tools with clear, compelling descriptions

## 🔮 Future Enhancements

### Potential Additions

- **Web search tool** for real-time data
- **Multiple PDF support** for broader knowledge base
- **Database integration** for structured data
- **Export functionality** for analysis results
- **Tool usage analytics** for optimization

### Architecture Improvements

- **Tool result caching** for performance
- **Async tool execution** for parallelization
- **Custom embedding models** for specialized domains
- **Tool composition** for complex workflows

## 📊 Performance Considerations

### Vector Search

- **Index Size**: Depends on PDF content volume
- **Query Speed**: ~100-500ms per search
- **Memory Usage**: Embeddings loaded into RAM

### Pandas Operations

- **Dataset Size**: 234 rows (very fast)
- **Query Generation**: ~1-2 seconds
- **Execution**: Nearly instantaneous

### LLM Calls

- **Tool Selection**: 1 call per user query
- **Response Generation**: 1 call per tool result
- **Token Usage**: ~100-500 tokens per interaction

Emi Roberti
