# Quick Start Guide - Kryon AI Agent Framework

This guide will help you get up and running with Kryon in under 10 minutes.

## Installation

```bash
pip install kryon-ai
```

## Basic Setup

### 1. Import Required Components

```python
from Kryon import Agent, GroqLLM
from Kryon.core.predefined_tools import explain, llm_summarize
```

### 2. Set Up Your LLM

Choose one of the supported LLM providers:

```python
# Groq (Fast and Free)
llm = GroqLLM(api_key="your-groq-api-key", model="openai/gpt-oss-120b")

# OpenAI  
# llm = OpenAILLM(api_key="your-openai-key", model="gpt-4o")

# Claude
# llm = ClaudeLLM(api_key="your-claude-key", model="claude-3.5-sonnet-20241022")
```

### 3. Create Your First Agent

```python
agent = Agent(
    name="MyFirstAgent",
    llm=llm,
    tools=[explain, llm_summarize],
    tasks=[
        "Explain artificial intelligence",
        "Summarize the explanation"
    ]
)
```

### 4. Run the Agent

```python
results = agent.run()
for i, result in enumerate(results):
    print(f"Task {i+1} Result: {result}")
```

## Complete Example

```python
from Kryon import Agent, GroqLLM
from Kryon.core.predefined_tools import explain, llm_summarize

def main():
    # Set up LLM
    llm = GroqLLM(
        api_key="your-groq-api-key-here",  # Replace with your key
        model="openai/gpt-oss-120b"
    )
    
    # Create agent
    agent = Agent(
        name="QuickStartAgent",
        llm=llm,
        tools=[explain, llm_summarize],
        tasks=[
            "Explain machine learning in simple terms",
            "Summarize the machine learning explanation"
        ]
    )
    
    # Execute tasks
    results = agent.run()
    
    # Display results
    print("=== Agent Results ===")
    for i, result in enumerate(results):
        print(f"\nTask {i+1}:")
        print(result)
        print("-" * 50)

if __name__ == "__main__":
    main()
```

## Getting API Keys

### Groq (Recommended for Getting Started)
1. Go to [console.groq.com](https://console.groq.com)
2. Sign up for a free account
3. Navigate to API Keys section
4. Create a new API key
5. Copy the key (starts with `gsk_`)

### OpenAI
1. Go to [platform.openai.com](https://platform.openai.com)
2. Sign in or create an account
3. Navigate to API Keys
4. Create new secret key
5. Copy the key (starts with `sk-`)

### Other Providers
- **Claude**: [console.anthropic.com](https://console.anthropic.com)
- **Gemini**: [ai.google.dev](https://ai.google.dev)

## Next Steps

### Add Memory (Optional)

```python
from Kryon.Database import LocalMemory

# Add memory to your agent
memory_backends = {
    "local": LocalMemory(file_path="my_agent_memory.json")
}

agent = Agent(
    name="MemoryAgent",
    llm=llm,
    tools=[explain, llm_summarize],
    tasks=["Explain blockchain", "Summarize blockchain explanation"],
    memory_backends=memory_backends  # Add this line
)

# Check memory after running
results = agent.run()
analytics = agent.get_memory_analytics()
print(f"Memory entries: {analytics['local']['total_entries']}")
```

### Add Web Search

```python
from Kryon.core.predefined_tools import search_web
import os

# Set your SerpAPI key (get from serpapi.com)
os.environ["SERP_API_KEY"] = "your-serpapi-key"

agent = Agent(
    name="SearchAgent", 
    llm=llm,
    tools=[search_web, llm_summarize],  # Add search_web
    tasks=[
        "Search for latest AI news",
        "Summarize the search results"
    ]
)

results = agent.run()
```

### Create Custom Tools

```python
from Kryon import tool
import requests

@tool
def get_weather(city: str) -> str:
    """Get weather information for a city."""
    # Replace with actual weather API
    api_key = "your-weather-api-key"
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"
    
    try:
        response = requests.get(url)
        data = response.json()
        temp = data["main"]["temp"] - 273.15  # Convert from Kelvin to Celsius
        description = data["weather"][0]["description"]
        return f"Weather in {city}: {temp:.1f}°C, {description}"
    except Exception as e:
        return f"Could not get weather for {city}: {str(e)}"

# Use the custom tool
agent = Agent(
    name="WeatherAgent",
    llm=llm, 
    tools=[get_weather],
    tasks=["Get weather for London"]
)

results = agent.run()
```

## Common Patterns

### Pattern 1: Information Processing

```python
# Research and analyze information
agent = Agent(
    name="Researcher",
    llm=llm,
    tools=[search_web, llm_summarize, explain],
    tasks=[
        "Search for quantum computing applications",
        "Summarize the search results", 
        "Explain quantum computing in simple terms"
    ]
)
```

### Pattern 2: Dynamic Task Execution

```python
# Execute tasks dynamically based on user input
def create_dynamic_agent(user_query):
    tasks = [
        f"Search for information about {user_query}",
        f"Explain {user_query} in simple terms",
        f"Summarize what we learned about {user_query}"
    ]
    
    return Agent(
        name="DynamicAgent",
        llm=llm,
        tools=[search_web, explain, llm_summarize],
        tasks=tasks
    )

# Usage
user_input = "renewable energy"
agent = create_dynamic_agent(user_input)
results = agent.run()
```

### Pattern 3: Multi-Step Workflow

```python
# Complex workflow with multiple agents
def research_workflow(topic):
    # Step 1: Research
    research_agent = Agent(
        name="Researcher",
        llm=llm,
        tools=[search_web],
        tasks=[f"Search for comprehensive information about {topic}"]
    )
    
    # Step 2: Analysis  
    analysis_agent = Agent(
        name="Analyzer", 
        llm=llm,
        tools=[explain, llm_summarize],
        tasks=[f"Explain {topic}", f"Summarize key points about {topic}"]
    )
    
    # Execute workflow
    research_results = research_agent.run()
    analysis_results = analysis_agent.run()
    
    return {
        "research": research_results,
        "analysis": analysis_results
    }

# Usage
results = research_workflow("artificial intelligence")
```

## Troubleshooting

### Issue: Import Error
```bash
# Error: ModuleNotFoundError: No module named 'Kryon'
pip install kryon-ai
```

### Issue: API Key Error
```python
# Error: Authentication failed
# Check your API key format and validity

import os
print("API Key:", os.getenv("GROQ_API_KEY"))  # Should not be None
```

### Issue: No Tools Found
```python
# Error: Agent doesn't use tools
# Make sure tools are properly imported and added

agent = Agent(
    name="TestAgent",
    llm=llm,
    tools=[explain, llm_summarize],  # Make sure this is not empty
    tasks=["Test task"]
)

print("Available tools:", list(agent.tools.keys()))
```

### Issue: Memory Not Working  
```python
# Check if memory backends are properly configured
from Kryon.Database import LocalMemory

memory = LocalMemory("test_memory.json")
agent = Agent(
    name="TestAgent", 
    llm=llm,
    memory_backends={"local": memory}  # Don't forget this
)

print("Multi-memory mode:", agent.use_multi_memory)  # Should be True
```

## Performance Tips

1. **Choose the Right LLM**: Groq for speed, OpenAI for quality, Claude for reasoning
2. **Limit Memory**: Set reasonable `max_entries` for memory backends
3. **Tool Efficiency**: Keep tools fast and lightweight
4. **Batch Tasks**: Process multiple related tasks in one agent run

## What's Next?

- Read the [Complete Documentation](README.md)
- Check out [Advanced Examples](examples/)
- Explore [Memory Backends](docs/MEMORY_BACKENDS.md)
- Learn about [Custom Tools](docs/TOOLS.md)
- See [Production Deployment](docs/DEPLOYMENT.md)

## Get Help

- **Documentation**: Full documentation in [README.md](README.md)
- **Examples**: See the `examples/` folder for more complex use cases
- **Issues**: Report bugs on GitHub Issues
- **Community**: Join our discussions for help and tips

Happy coding with Kryon! 🚀