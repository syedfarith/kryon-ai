# Enhanced Memory Management - Usage Guide

## Overview
The Kryon framework now includes **comprehensive memory management** that maintains full backward compatibility while adding powerful context-aware features.

## 🔄 Backward Compatibility
All existing code works unchanged:
```python
from Kryon.core.agent import Agent
from Kryon.llms.openai_llm import OpenAILLM

# Existing agent creation - no changes needed
agent = Agent("MyAgent", llm, tools=[my_tool], tasks=["task1", "task2"])
agent.run()  # Works exactly as before
```

## 🚀 Enhanced Features

### 1. Context-Aware Agent Decisions
The agent now uses memory context in LLM decision-making:

```python
# After running multiple tasks, the agent remembers:
# - Previous tool selections
# - Task outcomes  
# - Error patterns
# - Success patterns

# This helps the LLM make better decisions based on history
```

### 2. Enhanced Memory with Metadata
```python
# Enhanced memory tracking
memory.add_enhanced("Starting complex analysis", "task", "high", {"priority": 1})
memory.add_enhanced("Analysis completed successfully", "result", "normal", {"tool_used": "analyzer"})
memory.add_enhanced("Connection timeout", "error", "critical", {"retry_count": 3})
```

### 3. Persistent Memory Across Sessions
```python
# Agent with persistent memory
memory_config = {
    "persistent_file": "agent_memory.json",
    "max_entries": 1000
}

agent = Agent(
    "PersistentAgent",
    llm,
    tools=[search_tool, analyze_tool],
    tasks=["Research AI trends"],
    memory_config=memory_config
)

# Memory persists between runs
```

### 4. Memory Analytics & Search
```python
# Get memory insights
stats = agent.memory.get_stats()
print(f"Total entries: {stats['total_entries']}")
print(f"Error count: {stats['types'].get('error', 0)}")

# Search memory content
errors = agent.memory.get_by_type("error", limit=5)
search_results = agent.memory.search_content("timeout", limit=3)

# Get contextual memory for task planning
context = agent.memory.get_context_for_task("new analysis task", max_entries=5)
```

## 📊 Memory Entry Types

| Type | Purpose | Context Level |
|------|---------|---------------|
| `task` | Task initiation | high |
| `result` | Task completion | normal |
| `decision` | Tool selection | high |
| `error` | Error occurrences | critical |
| `response` | Direct LLM responses | normal |
| `summary` | Memory compaction | low |

## 🔧 Memory Management Features

### Automatic Memory Compaction
```python
# When memory exceeds max_entries (default: 1000):
# - Recent 70% of entries are kept
# - Older entries are summarized
# - System remains performant
```

### Context-Level Prioritization
```python
# High/Critical entries get priority in context retrieval
# Ensures most important information reaches the LLM
```

### Error Recovery
```python
# Errors are logged with full context:
# - Tool attempted
# - Error message
# - Timestamp
# - Metadata

# Helps prevent repeated mistakes
```

## 💡 Best Practices

### 1. Use Memory Configuration for Long-Running Agents
```python
memory_config = {
    "persistent_file": f"agent_{agent_name}_memory.json",
    "max_entries": 2000  # Adjust based on needs
}
```

### 2. Monitor Memory Statistics
```python
# Periodically check memory health
stats = agent.memory.get_stats()
if stats['types'].get('error', 0) > 10:
    print("High error rate detected!")
```

### 3. Search Memory for Patterns
```python
# Before starting similar tasks
similar_tasks = agent.memory.search_content("data analysis")
errors = agent.memory.get_by_type("error")
```

## 🎯 Example: Enhanced Agent with Full Memory Features

```python
from Kryon.core.agent import Agent
from Kryon.llms.openai_llm import OpenAILLM
from Kryon.core.tool import tool

@tool
def web_search(query: str, llm):
    # Your web search implementation
    return f"Search results for: {query}"

@tool 
def analyze_data(data: str, llm):
    # Your analysis implementation  
    return f"Analysis of: {data}"

# Enhanced agent setup
memory_config = {
    "persistent_file": "research_agent_memory.json",
    "max_entries": 1500
}

llm = OpenAILLM(api_key="your-key", model="gpt-4")

agent = Agent(
    name="ResearchAgent",
    llm=llm,
    tools=[web_search, analyze_data],
    tasks=[
        "Search for latest AI developments",
        "Analyze the search results", 
        "Provide summary of key trends"
    ],
    memory_config=memory_config
)

# Run with enhanced memory
results = agent.run()

# Check what the agent learned
print("\n=== Agent Memory Insights ===")
stats = agent.memory.get_stats()
print(f"Total memories: {stats['total_entries']}")
print(f"Memory types: {stats['types']}")

# Get recent context
context = agent.memory.get_context_for_task("future task")
print(f"\nRecent context:\n{context}")
```

## 🔍 Memory Inspection Commands

```python
# View all memory entries
all_memories = agent.memory.get_all()

# Get enhanced entries with metadata
enhanced_entries = agent.memory.enhanced_history

# Search for specific content
search_results = agent.memory.search_content("keyword")

# Get entries by type
tasks = agent.memory.get_by_type("task")
errors = agent.memory.get_by_type("error") 
decisions = agent.memory.get_by_type("decision")

# Clear memory if needed
agent.memory.clear()
```

The enhanced memory system transforms Kryon agents from stateless processors into **context-aware, learning entities** that improve their decision-making over time while maintaining perfect backward compatibility with existing code.