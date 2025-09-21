# Memory Backends Guide - Kryon AI Agent Framework

This guide covers everything you need to know about Kryon's memory system, including setup, configuration, and best practices.

## Overview

Kryon's memory system allows agents to remember past interactions, creating context-aware conversations and improved decision making. The framework supports multiple memory backends that can be used individually or combined.

## Memory Modes

### Legacy Mode (Simple)

```python
# No memory_backends parameter = Legacy mode
agent = Agent(name="SimpleAgent", llm=llm)

# Uses built-in Memory class
print(agent.use_multi_memory)  # False
print(type(agent.memory))      # <class 'Kryon.core.memory.Memory'>
```

**Use Cases:**
- Simple applications
- Backward compatibility
- Quick prototyping

### Multi-Memory Mode (Advanced)

```python
from Kryon.Database import LocalMemory

# With memory_backends parameter = Multi-memory mode
agent = Agent(
    name="AdvancedAgent", 
    llm=llm,
    memory_backends={"local": LocalMemory()}
)

print(agent.use_multi_memory)  # True
print(agent.memory)            # None (uses memory_backends instead)
```

**Use Cases:**
- Production applications
- Multiple data sources
- Scalable storage
- Advanced analytics

## Memory Backends

### LocalMemory - JSON File Storage

Perfect for development and small-scale deployments.

#### Basic Setup

```python
from Kryon.Database import LocalMemory

memory = LocalMemory(
    file_path="agent_memory.json",
    max_entries=1000
)
```

#### Advanced Configuration

```python
memory = LocalMemory(
    file_path="/path/to/production/memory.json",
    max_entries=5000
)

# Use in agent
agent = Agent(
    name="ProductionAgent",
    llm=llm,
    memory_backends={"local": memory}
)
```

#### Features

- ✅ **File Persistence**: Data survives restarts
- ✅ **Automatic Compaction**: Removes old entries when limit reached
- ✅ **Cross-Platform**: Works on Windows, macOS, Linux
- ✅ **No Dependencies**: Uses only Python standard library

#### Storage Format

```json
[
  {
    "id": "entry_1234567890",
    "content": "Task: Search for AI news",
    "type": "task", 
    "priority": "high",
    "timestamp": "2024-01-01T10:00:00.000000",
    "metadata": {
      "agent_name": "NewsAgent",
      "session_id": "abc123"
    }
  }
]
```

#### Performance Characteristics

| Metric | Value |
|--------|-------|
| **Max Recommended Entries** | 1,000 - 5,000 |
| **Read Speed** | Very Fast |
| **Write Speed** | Fast |
| **Search Speed** | Medium (linear scan) |
| **Memory Usage** | Low |

---

### MongoMemory - MongoDB Storage

Ideal for production applications with multiple agents.

#### Prerequisites

```bash
pip install pymongo
```

#### Basic Setup

```python
from Kryon.Database import MongoMemory

# Local MongoDB
memory = MongoMemory()

# Custom configuration
memory = MongoMemory(
    uri="mongodb://localhost:27017",
    database="kryon_production", 
    collection="agent_memory",
    max_entries=50000
)
```

#### Production Setup

```python
# MongoDB Atlas (Cloud)
memory = MongoMemory(
    uri="mongodb+srv://username:password@cluster.mongodb.net/database",
    database="production_agents",
    collection="memory_store"
)

# Replica Set
memory = MongoMemory(
    uri="mongodb://host1:27017,host2:27017,host3:27017/database?replicaSet=rs0"
)
```

#### Features

- ✅ **Scalable Storage**: Millions of entries
- ✅ **Advanced Querying**: Full-text search, complex filters
- ✅ **Multi-Agent Support**: Shared memory across agents
- ✅ **Production Ready**: High availability, replication

#### Database Schema

```javascript
// Collection: agent_memory
{
  "_id": ObjectId("..."),
  "id": "entry_1234567890",
  "content": "Task completed successfully", 
  "type": "result",
  "priority": "normal",
  "timestamp": ISODate("2024-01-01T10:00:00.000Z"),
  "metadata": {
    "agent_name": "ProductionAgent",
    "tool_used": "search_web",
    "success": true
  }
}
```

#### Indexes

MongoMemory automatically creates these indexes for optimal performance:

```javascript
// Time-based queries
db.agent_memory.createIndex({"timestamp": 1})

// Type filtering  
db.agent_memory.createIndex({"type": 1})

// Full-text search
db.agent_memory.createIndex({"content": "text", "metadata": "text"})

// Compound index for complex queries
db.agent_memory.createIndex({"type": 1, "timestamp": -1})
```

#### Performance Characteristics

| Metric | Value |
|--------|-------|
| **Max Recommended Entries** | 100,000+ |
| **Read Speed** | Fast (with indexes) |
| **Write Speed** | Fast |
| **Search Speed** | Very Fast |
| **Memory Usage** | Medium |

---

### VectorMemory - Semantic Search

Best for applications requiring intelligent context retrieval based on meaning rather than keywords.

#### Prerequisites

```bash
# For Pinecone
pip install pinecone-client openai

# For ChromaDB
pip install chromadb openai
```

#### Pinecone Setup

```python
from Kryon.Database import VectorMemory

memory = VectorMemory(
    provider="pinecone",
    index_name="agent-memory-prod",
    pinecone_api_key="your-pinecone-api-key",
    openai_api_key="your-openai-api-key"
)
```

#### ChromaDB Setup

```python
memory = VectorMemory(
    provider="chroma",
    persist_directory="./vector_memory",
    collection_name="agent_memory",
    openai_api_key="your-openai-api-key"
)
```

#### Features

- ✅ **Semantic Search**: Find relevant content by meaning
- ✅ **Embedding-Based**: Uses OpenAI embeddings (1536 dimensions)
- ✅ **Context Awareness**: Intelligent context retrieval
- ✅ **Scalable**: Handle millions of vectors

#### How It Works

1. **Storage**: Content is converted to embeddings using OpenAI's `text-embedding-ada-002`
2. **Retrieval**: Query is embedded and similar vectors are found using cosine similarity
3. **Results**: Most semantically similar entries are returned

```python
# Example: These queries would find similar content
query1 = "machine learning algorithms"
query2 = "AI model training"  # Semantically similar
query3 = "weather forecast"   # Different topic
```

#### Performance Characteristics

| Metric | Pinecone | ChromaDB |
|--------|----------|----------|
| **Max Entries** | 100M+ | 1M+ |
| **Query Speed** | Very Fast | Fast |
| **Setup Complexity** | Medium | Low |
| **Cost** | Paid service | Free/Open source |

---

## Multi-Backend Configuration

Combine multiple backends for optimal performance and reliability.

### Basic Multi-Backend

```python
from Kryon.Database import LocalMemory, MongoMemory

memory_backends = {
    "local": LocalMemory(file_path="backup.json"),
    "mongo": MongoMemory(uri="mongodb://localhost:27017")
}

agent = Agent(
    name="MultiBackendAgent",
    llm=llm,
    memory_backends=memory_backends
)
```

### Production Multi-Backend

```python
from Kryon.Database import LocalMemory, MongoMemory, VectorMemory
import os

memory_backends = {
    # Fast local backup
    "local": LocalMemory(
        file_path="production_backup.json",
        max_entries=1000
    ),
    
    # Scalable primary storage
    "mongo": MongoMemory(
        uri=os.getenv("MONGODB_URI"),
        database="production",
        collection="agent_memory",
        max_entries=100000
    ),
    
    # Semantic search capability
    "vector": VectorMemory(
        provider="pinecone",
        index_name="production-memory",
        pinecone_api_key=os.getenv("PINECONE_API_KEY"),
        openai_api_key=os.getenv("OPENAI_API_KEY")
    )
}

agent = Agent(
    name="ProductionAgent",
    llm=llm,
    memory_backends=memory_backends
)
```

### Retrieval Strategy

When using multiple backends, Kryon uses an intelligent fallback strategy:

1. **Vector Memory** (best semantic matching)
2. **MongoDB** (good text search and filtering)  
3. **Local Memory** (basic but reliable)

```python
# This search will try vector first, then mongo, then local
context = agent._get_context_intelligent("machine learning", max_entries=5)
```

## Memory Operations

### Adding Entries

```python
# Automatic (during agent execution)
agent.run_task("Search for AI news")  # Automatically adds task, decision, result

# Manual (in custom tools)
@tool
def custom_tool(input_data: str) -> str:
    result = process_data(input_data)
    
    # Add custom entry
    if hasattr(agent, 'memory_backends'):
        for backend in agent.memory_backends.values():
            backend.add(
                content=f"Processed: {input_data}",
                entry_type="processing",
                priority="normal",
                metadata={"processing_time": 2.5}
            )
    
    return result
```

### Querying Memory

#### Get Context for Task

```python
# Get relevant context for a specific task
context = memory.get_context_for_task("machine learning", max_entries=5)

for entry in context:
    print(f"{entry['type']}: {entry['content'][:100]}...")
```

#### Get Entries by Type

```python
# Get all tasks
tasks = memory.get_by_type("task", limit=10)

# Get all errors
errors = memory.get_by_type("error", limit=20)

# Get all results
results = memory.get_by_type("result", limit=15)
```

#### Search Content

```python
# Search for specific content
results = memory.search_content("artificial intelligence", limit=10)

# Search with different queries
ai_entries = memory.search_content("AI OR machine learning", limit=5)
```

### Memory Analytics

#### Basic Analytics

```python
analytics = agent.get_memory_analytics()

print(f"Total entries: {analytics['local']['total_entries']}")
print(f"Memory types: {analytics['local']['types']}")
print(f"Priority distribution: {analytics['local']['priorities']}")
```

#### Advanced Analytics

```python
def analyze_agent_performance(agent):
    analytics = agent.get_memory_analytics()
    
    for backend_name, stats in analytics.items():
        print(f"\n=== {backend_name.upper()} Backend ===")
        
        if 'error' in stats:
            print(f"⚠️  Backend Error: {stats['error']}")
            continue
            
        total = stats.get('total_entries', 0)
        types = stats.get('types', {})
        
        print(f"📊 Total Entries: {total}")
        print(f"📋 Entry Types: {types}")
        
        # Calculate success rate
        results = types.get('result', 0)
        errors = types.get('error', 0)
        if results + errors > 0:
            success_rate = (results / (results + errors)) * 100
            print(f"✅ Success Rate: {success_rate:.1f}%")
        
        # Memory utilization
        max_entries = stats.get('max_entries', 0)
        if max_entries > 0:
            utilization = (total / max_entries) * 100
            print(f"💾 Memory Usage: {utilization:.1f}%")

# Usage
analyze_agent_performance(agent)
```

## Best Practices

### Memory Size Management

```python
# ✅ Good: Set reasonable limits
LocalMemory(max_entries=1000)    # Small applications
LocalMemory(max_entries=5000)    # Medium applications
MongoMemory(max_entries=50000)   # Large applications

# ❌ Bad: Unlimited growth
LocalMemory(max_entries=999999)  # Will slow down over time
```

### Entry Types and Priorities

```python
# ✅ Good: Use meaningful types and priorities
memory.add("Critical system error", "error", "critical")
memory.add("Task completed", "result", "normal") 
memory.add("Debug info", "debug", "low")

# ❌ Bad: Generic types
memory.add("Something happened", "general", "normal")
```

### Metadata Usage

```python
# ✅ Good: Rich metadata for better filtering and analysis
memory.add(
    content="Search completed successfully",
    entry_type="result",
    priority="normal",
    metadata={
        "tool_used": "search_web",
        "query": "AI news",
        "results_count": 10,
        "execution_time": 2.3,
        "success": True
    }
)

# ❌ Bad: No metadata
memory.add("Search done", "result", "normal")
```

### Error Handling

```python
# ✅ Good: Graceful fallback
try:
    memory = MongoMemory(uri="mongodb://prod-server:27017")
except Exception as e:
    print(f"MongoDB connection failed: {e}")
    # Fall back to local memory
    memory = LocalMemory("fallback_memory.json")

# ❌ Bad: No fallback
memory = MongoMemory(uri="mongodb://unreliable-server:27017")
# Crashes if server is down
```

### Multi-Backend Strategy

```python
# ✅ Good: Complementary backends
memory_backends = {
    "local": LocalMemory(max_entries=500),      # Fast local backup
    "mongo": MongoMemory(max_entries=50000),    # Scalable storage
    "vector": VectorMemory(provider="chroma")    # Semantic search
}

# ❌ Bad: Redundant backends
memory_backends = {
    "local1": LocalMemory("file1.json"),
    "local2": LocalMemory("file2.json"),       # Unnecessary duplication
    "local3": LocalMemory("file3.json")
}
```

## Troubleshooting

### Common Issues

#### Memory Not Persisting

```python
# Check file permissions and path
memory = LocalMemory("./data/memory.json")  # Ensure ./data/ exists

# Verify writes are happening
result = memory.add("test", "test", "normal")
print(f"Write successful: {result}")  # Should be True
```

#### MongoDB Connection Issues

```python
# Test connection
try:
    from pymongo import MongoClient
    client = MongoClient("mongodb://localhost:27017", serverSelectionTimeoutMS=5000)
    client.server_info()  # Forces connection
    print("MongoDB connected successfully")
except Exception as e:
    print(f"MongoDB connection failed: {e}")
```

#### Vector Memory Issues

```python
# Check API keys
import os
print("OpenAI API Key:", "Set" if os.getenv("OPENAI_API_KEY") else "Missing")
print("Pinecone API Key:", "Set" if os.getenv("PINECONE_API_KEY") else "Missing")

# Test embedding generation
try:
    memory = VectorMemory(provider="chroma", persist_directory="./test_vectors")
    result = memory.add("test content", "test", "normal")
    print(f"Vector storage working: {result}")
except Exception as e:
    print(f"Vector memory error: {e}")
```

### Performance Issues

#### Slow Queries

```python
# For MongoDB: Check if indexes exist
def check_mongo_indexes(memory):
    collection = memory.collection
    indexes = list(collection.list_indexes())
    for idx in indexes:
        print(f"Index: {idx['name']} -> {idx.get('key', {})}")

# For Local: Consider reducing max_entries
if analytics['local']['total_entries'] > 2000:
    print("Consider reducing max_entries or switching to MongoDB")
```

#### High Memory Usage

```python
# Monitor memory backends
def monitor_memory_usage(agent):
    import psutil
    import os
    
    process = psutil.Process(os.getpid())
    memory_mb = process.memory_info().rss / 1024 / 1024
    
    analytics = agent.get_memory_analytics()
    total_entries = sum(
        stats.get('total_entries', 0) 
        for stats in analytics.values() 
        if isinstance(stats, dict)
    )
    
    print(f"Process Memory: {memory_mb:.1f} MB")
    print(f"Total Entries: {total_entries}")
    print(f"MB per Entry: {memory_mb/max(total_entries, 1):.3f}")

monitor_memory_usage(agent)
```

## Migration Guide

### From Legacy to Multi-Memory

```python
# Before (Legacy)
agent = Agent(
    name="OldAgent",
    llm=llm,
    memory_config={"persistent_file": "old_memory.json"}
)

# After (Multi-Memory)
agent = Agent(
    name="NewAgent", 
    llm=llm,
    memory_backends={
        "local": LocalMemory(file_path="new_memory.json")
    }
)
```

### Adding New Backends

```python
# Start with local
agent = Agent(name="Agent", llm=llm, memory_backends={
    "local": LocalMemory()
})

# Add MongoDB later
from Kryon.Database import MongoMemory
mongo_backend = MongoMemory()
agent.add_memory_backend("mongo", mongo_backend)

# Verify addition
print(f"Backends: {list(agent.memory_backends.keys())}")
```

## Advanced Patterns

### Custom Memory Backend

```python
from Kryon.Database.base import BaseMemory
import redis

class RedisMemory(BaseMemory):
    def __init__(self, redis_url="redis://localhost:6379"):
        self.redis = redis.from_url(redis_url)
    
    def add(self, content, entry_type="general", priority="normal", metadata=None):
        entry = {
            "content": content,
            "type": entry_type, 
            "priority": priority,
            "timestamp": datetime.utcnow().isoformat(),
            "metadata": metadata or {}
        }
        
        key = f"memory:{uuid.uuid4()}"
        self.redis.hset(key, mapping=entry)
        self.redis.expire(key, 86400 * 30)  # 30 day TTL
        return True
    
    # Implement other abstract methods...
    def get_context_for_task(self, task, max_entries=5):
        # Implementation
        pass

# Usage
custom_memory = RedisMemory("redis://localhost:6379")
agent = Agent(name="Agent", llm=llm, memory_backends={"redis": custom_memory})
```

### Memory Synchronization

```python
def sync_memories(source_agent, target_agent):
    """Sync memory from one agent to another."""
    source_analytics = source_agent.get_memory_analytics()
    
    for backend_name, backend in source_agent.memory_backends.items():
        if backend_name in target_agent.memory_backends:
            # Get all entries from source
            all_entries = backend.search_content("", limit=1000)
            
            # Add to target
            target_backend = target_agent.memory_backends[backend_name]
            for entry in all_entries:
                target_backend.add(
                    entry['content'],
                    entry['type'],
                    entry['priority'], 
                    entry.get('metadata')
                )
            
            print(f"Synced {len(all_entries)} entries for {backend_name}")

# Usage
sync_memories(production_agent, backup_agent)
```

This comprehensive guide should help you understand and implement Kryon's memory system effectively. Choose the right backends for your use case and follow the best practices for optimal performance.