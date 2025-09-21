# API Reference - Kryon AI Agent Framework

## Core Classes

### Agent

The main class for creating and managing AI agents.

#### Class: `Agent`

```python
class Agent:
    def __init__(
        self,
        name: str,
        llm: BaseLLM,
        tools: Optional[List[Callable]] = None,
        tasks: Optional[List[str]] = None,
        memory_config: Optional[Dict[str, Any]] = None,
        memory_backends: Optional[Dict[str, BaseMemory]] = None
    )
```

**Parameters:**

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `name` | `str` | ✅ | - | Unique identifier for the agent |
| `llm` | `BaseLLM` | ✅ | - | Language model instance |
| `tools` | `List[Callable]` | ❌ | `[]` | List of tool functions |
| `tasks` | `List[str]` | ❌ | `[]` | List of tasks to execute |
| `memory_config` | `Dict[str, Any]` | ❌ | `None` | Legacy memory configuration |
| `memory_backends` | `Dict[str, BaseMemory]` | ❌ | `None` | Memory backend instances |

**Properties:**

| Property | Type | Description |
|----------|------|-------------|
| `name` | `str` | Agent identifier |
| `llm` | `BaseLLM` | Language model instance |
| `tools` | `Dict[str, Callable]` | Available tools mapping |
| `tasks` | `List[str]` | Tasks to execute |
| `use_multi_memory` | `bool` | Whether multi-memory mode is enabled |
| `memory_backends` | `Dict[str, BaseMemory]` | Memory backend instances |
| `memory` | `Memory` | Legacy memory instance (legacy mode only) |

#### Methods

##### `run() -> List[str]`

Executes all configured tasks sequentially.

**Returns:** `List[str]` - Results from each task execution

**Example:**
```python
agent = Agent(name="MyAgent", llm=llm, tasks=["Task 1", "Task 2"])
results = agent.run()
# Returns: ["Result from Task 1", "Result from Task 2"]
```

**Raises:**
- `Exception` - If task execution fails

---

##### `run_task(task: str) -> str`

Executes a single task.

**Parameters:**
- `task` (`str`) - The task description to execute

**Returns:** `str` - Task execution result

**Example:**
```python
result = agent.run_task("Explain quantum computing")
# Returns: "Quantum computing is a method of computation..."
```

**Process:**
1. Adds task to memory
2. Retrieves relevant context
3. Creates decision prompt for LLM
4. Executes selected tool or direct response
5. Logs result to memory

---

##### `get_memory_analytics() -> Dict[str, Dict[str, Any]]`

Returns comprehensive memory usage statistics.

**Returns:** `Dict[str, Dict[str, Any]]` - Analytics data

**Multi-Memory Mode Response:**
```python
{
    "local": {
        "backend": "LocalMemory",
        "file_path": "agent_memory.json",
        "total_entries": 150,
        "max_entries": 1000,
        "types": {"task": 50, "result": 75, "decision": 25},
        "priorities": {"high": 30, "normal": 100, "low": 20},
        "oldest_entry": "2024-01-01T10:00:00.000000",
        "newest_entry": "2024-01-02T15:30:00.000000"
    },
    "mongo": {
        "backend": "MongoMemory",
        "database": "kryon_agents",
        "collection": "agent_memory",
        "total_entries": 200,
        "types": {"task": 60, "result": 100, "error": 40}
    }
}
```

**Legacy Mode Response:**
```python
{
    "legacy": {
        "entries": 25
    }
}
```

---

##### `add_memory_backend(name: str, backend: BaseMemory) -> None`

Adds a memory backend to multi-memory mode agents.

**Parameters:**
- `name` (`str`) - Backend identifier
- `backend` (`BaseMemory`) - Memory backend instance

**Raises:**
- `RuntimeError` - If called on legacy mode agent

**Example:**
```python
from Kryon.Database import MongoMemory
mongo_backend = MongoMemory(uri="mongodb://localhost:27017")
agent.add_memory_backend("mongo", mongo_backend)
```

---

##### `remove_memory_backend(name: str) -> bool`

Removes a memory backend from the agent.

**Parameters:**
- `name` (`str`) - Backend identifier to remove

**Returns:** `bool` - `True` if removed, `False` if not found or protected

**Note:** Cannot remove the "local" backend

**Example:**
```python
success = agent.remove_memory_backend("mongo")
if success:
    print("MongoDB backend removed")
```

---

##### `clear_all_memory() -> Union[Dict[str, bool], bool]`

Clears all memory data from all backends.

**Returns:**
- `Dict[str, bool]` - Success status per backend (multi-memory mode)
- `bool` - Success status (legacy mode)

**Example:**
```python
# Multi-memory mode
result = agent.clear_all_memory()
# Returns: {"local": True, "mongo": True, "vector": False}

# Legacy mode  
result = agent.clear_all_memory()
# Returns: True
```

---

### Memory Backend Classes

#### Abstract Base: `BaseMemory`

All memory backends inherit from this abstract base class.

```python
from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
from datetime import datetime

class BaseMemory(ABC):
    @abstractmethod
    def add(
        self, 
        content: str, 
        entry_type: str = "general", 
        priority: str = "normal", 
        metadata: Optional[Dict[str, Any]] = None
    ) -> bool:
        """Add an entry to memory."""
        pass
    
    @abstractmethod
    def get_context_for_task(self, task: str, max_entries: int = 5) -> List[Dict[str, Any]]:
        """Get relevant context for a task."""
        pass
    
    @abstractmethod
    def get_by_type(self, entry_type: str, limit: int = 10) -> List[Dict[str, Any]]:
        """Get entries by type."""
        pass
    
    @abstractmethod
    def search_content(self, query: str, limit: int = 10) -> List[Dict[str, Any]]:
        """Search content by query."""
        pass
    
    @abstractmethod
    def get_analytics(self) -> Dict[str, Any]:
        """Get memory analytics."""
        pass
    
    @abstractmethod
    def clear(self) -> bool:
        """Clear all memory data."""
        pass
```

#### Entry Format

All memory backends store entries in this standardized format:

```python
{
    "id": "unique-identifier",
    "content": "Entry content",
    "type": "task|result|decision|error|general",
    "priority": "low|normal|high|critical", 
    "timestamp": "2024-01-01T10:00:00.000000",
    "metadata": {
        "tool_used": "search_web",
        "success": True,
        # ... additional metadata
    }
}
```

---

#### Class: `LocalMemory`

JSON file-based memory backend.

```python
class LocalMemory(BaseMemory):
    def __init__(
        self,
        file_path: str = "agent_memory.json",
        max_entries: int = 1000
    )
```

**Parameters:**
- `file_path` (`str`) - Path to JSON storage file
- `max_entries` (`int`) - Maximum entries before compaction

**Features:**
- ✅ File-based persistence
- ✅ Automatic compaction
- ✅ Cross-platform compatibility
- ✅ No external dependencies

**Methods:**

##### `add(content: str, entry_type: str = "general", priority: str = "normal", metadata: Dict = None) -> bool`

**Example:**
```python
memory = LocalMemory("my_memory.json")
success = memory.add(
    content="Task completed successfully",
    entry_type="result",
    priority="high",
    metadata={"tool": "search_web", "duration": 2.5}
)
```

##### `get_context_for_task(task: str, max_entries: int = 5) -> List[Dict[str, Any]]`

**Algorithm:**
1. Splits task into keywords
2. Searches for keyword matches in content
3. Prioritizes high-priority entries
4. Returns most recent relevant entries

**Example:**
```python
context = memory.get_context_for_task("search for AI news", max_entries=3)
# Returns list of relevant entries
```

##### `get_analytics() -> Dict[str, Any]`

**Returns:**
```python
{
    "backend": "LocalMemory",
    "file_path": "agent_memory.json",
    "total_entries": 150,
    "max_entries": 1000,
    "types": {"task": 50, "result": 75, "decision": 25},
    "priorities": {"high": 30, "normal": 100, "low": 20},
    "oldest_entry": "2024-01-01T10:00:00.000000",
    "newest_entry": "2024-01-02T15:30:00.000000"
}
```

**Compaction Behavior:**
- Triggers when entries exceed `max_entries`
- Keeps most recent 70% of entries
- Removes oldest 30% of entries
- Preserves high-priority entries

---

#### Class: `MongoMemory`

MongoDB-based memory backend for scalable storage.

```python
class MongoMemory(BaseMemory):
    def __init__(
        self,
        uri: str = "mongodb://localhost:27017",
        database: str = "kryon_agents",
        collection: str = "agent_memory",
        max_entries: int = 10000
    )
```

**Parameters:**
- `uri` (`str`) - MongoDB connection URI
- `database` (`str`) - Database name
- `collection` (`str`) - Collection name
- `max_entries` (`int`) - Maximum entries before cleanup

**Requirements:**
```bash
pip install pymongo
```

**Features:**
- ✅ Scalable storage
- ✅ Advanced querying
- ✅ Multi-agent support
- ✅ Production-ready

**Connection Examples:**
```python
# Local MongoDB
memory = MongoMemory()

# Remote MongoDB
memory = MongoMemory(uri="mongodb://user:pass@host:port/db")

# MongoDB Atlas
memory = MongoMemory(uri="mongodb+srv://user:pass@cluster.mongodb.net/db")
```

**Index Creation:**
The backend automatically creates these indexes:
- `{"timestamp": 1}` - For time-based queries
- `{"type": 1}` - For type filtering
- `{"content": "text"}` - For full-text search

---

#### Class: `VectorMemory`

Vector database backend for semantic search using embeddings.

```python
class VectorMemory(BaseMemory):
    def __init__(
        self,
        provider: str,  # "pinecone" or "chroma"
        openai_api_key: str,
        # Pinecone specific
        index_name: Optional[str] = None,
        pinecone_api_key: Optional[str] = None,
        # ChromaDB specific
        persist_directory: Optional[str] = None,
        collection_name: Optional[str] = "agent_memory"
    )
```

**Providers:**

##### Pinecone Configuration
```python
memory = VectorMemory(
    provider="pinecone",
    index_name="agent-memory-index",
    pinecone_api_key="your-pinecone-api-key",
    openai_api_key="your-openai-api-key"
)
```

**Requirements:**
```bash
pip install pinecone-client openai
```

##### ChromaDB Configuration  
```python
memory = VectorMemory(
    provider="chroma",
    persist_directory="./vector_memory",
    collection_name="agent_memory",
    openai_api_key="your-openai-api-key"
)
```

**Requirements:**
```bash
pip install chromadb openai
```

**Features:**
- ✅ Semantic similarity search
- ✅ Embedding-based retrieval
- ✅ Context-aware results
- ✅ Scalable vector operations

**Embedding Model:**
- Uses OpenAI's `text-embedding-ada-002`
- 1536-dimensional vectors
- Cosine similarity matching

---

### LLM Classes

#### Abstract Base: `BaseLLM`

```python
from abc import ABC, abstractmethod

class BaseLLM(ABC):
    @abstractmethod
    def generate(self, prompt: str) -> str:
        """Generate text response for the given prompt."""
        pass
```

#### Class: `OpenAILLM`

```python
class OpenAILLM(BaseLLM):
    def __init__(
        self,
        api_key: str,
        model: str = "gpt-4o",
        temperature: float = 0.7,
        max_tokens: int = 1000
    )
```

**Parameters:**
- `api_key` (`str`) - OpenAI API key
- `model` (`str`) - Model name (gpt-4o, gpt-3.5-turbo, etc.)
- `temperature` (`float`) - Sampling temperature (0.0 to 2.0)
- `max_tokens` (`int`) - Maximum response length

**Supported Models:**
- `gpt-4o` - Latest GPT-4 Omni
- `gpt-4o-mini` - Smaller, faster GPT-4
- `gpt-3.5-turbo` - Fast and efficient

#### Class: `ClaudeLLM`

```python
class ClaudeLLM(BaseLLM):
    def __init__(
        self,
        api_key: str,
        model: str = "claude-3.5-sonnet-20241022",
        max_tokens: int = 1000
    )
```

**Supported Models:**
- `claude-3.5-sonnet-20241022` - Latest Sonnet
- `claude-3-haiku-20240307` - Fast responses

#### Class: `GeminiLLM`

```python
class GeminiLLM(BaseLLM):
    def __init__(
        self,
        api_key: str,
        model: str = "gemini-1.5-flash",
        temperature: float = 0.7
    )
```

**Supported Models:**
- `gemini-1.5-pro` - Advanced reasoning
- `gemini-1.5-flash` - Fast responses

#### Class: `GroqLLM`

```python
class GroqLLM(BaseLLM):
    def __init__(
        self,
        api_key: str,
        model: str = "openai/gpt-oss-120b",
        temperature: float = 0.7,
        max_tokens: int = 1000
    )
```

**Supported Models:**
- `openai/gpt-oss-120b` - Open source GPT
- `llama-3.1-70b-versatile` - Llama 3.1 70B

---

### Tools System

#### Decorator: `@tool`

Converts regular functions into agent tools.

```python
from Kryon import tool

@tool
def function_name(param1: type1, param2: type2) -> str:
    """
    Function description that the LLM will use to understand the tool.
    
    Args:
        param1: Description of parameter 1
        param2: Description of parameter 2
    
    Returns:
        String result that will be provided to the agent
    """
    # Function implementation
    return "result"
```

**Requirements:**
1. Must return a string
2. Should include comprehensive docstring
3. Should handle exceptions gracefully
4. Parameters should have type hints

#### Built-in Tools

##### `search_web(query: str) -> str`

```python
from Kryon.core.predefined_tools import search_web

# Requires SERP_API_KEY environment variable
result = search_web("Python programming tutorials")
```

##### `llm_summarize(text: str, llm: BaseLLM) -> str`

```python
from Kryon.core.predefined_tools import llm_summarize

# Automatically receives LLM instance from agent
result = llm_summarize("Long text to summarize...")
```

##### `explain(topic: str, llm: BaseLLM) -> str`

```python
from Kryon.core.predefined_tools import explain

result = explain("quantum computing")
```

##### `chat_agent(message: str, llm: BaseLLM) -> str`

```python
from Kryon.core.predefined_tools import chat_agent

result = chat_agent("Hello, how are you?")
```

## Error Handling

### Exception Types

#### `AgentExecutionError`
Raised when agent task execution fails.

#### `MemoryBackendError`  
Raised when memory operations fail.

#### `ToolExecutionError`
Raised when tool execution fails.

### Error Handling Patterns

```python
from Kryon import Agent, AgentExecutionError

try:
    agent = Agent(name="MyAgent", llm=llm)
    results = agent.run()
except AgentExecutionError as e:
    print(f"Agent execution failed: {e}")
    # Handle gracefully
except Exception as e:
    print(f"Unexpected error: {e}")
    # Log and handle
```

## Performance Guidelines

### Memory Backend Performance

| Backend | Best For | Max Recommended Entries | Query Speed |
|---------|----------|------------------------|-------------|
| `LocalMemory` | Development, small datasets | 1,000 | Fast |
| `MongoMemory` | Production, structured data | 100,000+ | Medium |
| `VectorMemory` | Semantic search, large datasets | 1,000,000+ | Variable |

### Tool Performance

- Keep tool execution time under 30 seconds
- Use async patterns for I/O operations  
- Cache results when appropriate
- Implement proper timeout handling

### LLM Performance

- Choose appropriate model for task complexity
- Adjust temperature for deterministic vs creative outputs
- Monitor token usage for cost optimization
- Implement rate limiting for production use

## Configuration

### Environment Variables

```bash
# LLM API Keys
export OPENAI_API_KEY="sk-..."
export ANTHROPIC_API_KEY="sk-ant-..."  
export GOOGLE_API_KEY="..."
export GROQ_API_KEY="gsk_..."

# Memory Backends
export MONGODB_URI="mongodb://localhost:27017"
export PINECONE_API_KEY="..."

# Tools
export SERP_API_KEY="..."  # For web search
```

### Configuration File Example

```python
# config.py
import os
from dataclasses import dataclass
from typing import Dict, Any

@dataclass
class KryonConfig:
    # Agent settings
    agent_name: str = "DefaultAgent"
    
    # LLM settings  
    llm_provider: str = "openai"
    llm_model: str = "gpt-4o"
    temperature: float = 0.7
    max_tokens: int = 1000
    
    # Memory settings
    memory_backends: Dict[str, Dict[str, Any]] = None
    
    # Tool settings
    enable_web_search: bool = True
    
    @classmethod
    def from_env(cls):
        return cls(
            agent_name=os.getenv("KRYON_AGENT_NAME", "DefaultAgent"),
            llm_provider=os.getenv("KRYON_LLM_PROVIDER", "openai"),
            llm_model=os.getenv("KRYON_LLM_MODEL", "gpt-4o"),
            temperature=float(os.getenv("KRYON_TEMPERATURE", "0.7")),
            max_tokens=int(os.getenv("KRYON_MAX_TOKENS", "1000")),
        )

# Usage
config = KryonConfig.from_env()
```