# LLM Integration Guide - Kryon AI Agent Framework

This guide covers all Large Language Model (LLM) integrations available in Kryon, including setup, configuration, and advanced usage patterns.

## Overview

Kryon supports multiple LLM providers through a unified interface, allowing you to:
- Switch between different LLM providers seamlessly
- Use provider-specific features and optimizations
- Implement custom LLM integrations
- Handle rate limits and error recovery automatically

## Supported LLM Providers

| Provider | Models | Strengths | Use Cases |
|----------|---------|-----------|-----------|
| **OpenAI** | GPT-3.5, GPT-4, GPT-4 Turbo | Quality, reasoning | General purpose, complex tasks |
| **Claude (Anthropic)** | Claude-3 Haiku, Sonnet, Opus | Safety, analysis | Code review, content analysis |
| **Gemini (Google)** | Gemini Pro, Ultra | Multimodal, fast | Image analysis, quick responses |
| **Groq** | Llama2, Mixtral | Speed, cost | Real-time applications, high volume |

## Quick Setup

### Environment Variables

Create a `.env` file in your project root:

```env
# OpenAI
OPENAI_API_KEY=sk-your-openai-key

# Claude/Anthropic  
ANTHROPIC_API_KEY=sk-ant-your-anthropic-key

# Google Gemini
GOOGLE_API_KEY=your-google-api-key

# Groq
GROQ_API_KEY=gsk_your-groq-key
```

### Basic Usage

```python
import os
from dotenv import load_dotenv
from Kryon.llms import OpenAILLM, ClaudeLLM, GeminiLLM, GroqLLM
from Kryon import Agent

load_dotenv()

# Choose your LLM
llm = OpenAILLM(api_key=os.getenv("OPENAI_API_KEY"))
# or
llm = ClaudeLLM(api_key=os.getenv("ANTHROPIC_API_KEY"))

# Create agent
agent = Agent(name="MyAgent", llm=llm)
```

## OpenAI Integration

### Configuration Options

```python
from Kryon.llms import OpenAILLM

# Basic setup
llm = OpenAILLM(
    api_key="sk-your-key",
    model="gpt-4",
    temperature=0.7,
    max_tokens=2000
)

# Advanced configuration
llm = OpenAILLM(
    api_key="sk-your-key",
    model="gpt-4-turbo-preview",
    temperature=0.3,        # Lower for more focused responses
    max_tokens=4000,        # Longer responses
    timeout=60,             # Request timeout in seconds
    max_retries=3,          # Retry failed requests
    organization="org-id"   # Organization ID (optional)
)
```

### Available Models

```python
# GPT-4 Models (Recommended)
llm = OpenAILLM(model="gpt-4")                    # Most capable
llm = OpenAILLM(model="gpt-4-turbo-preview")     # Faster, cheaper GPT-4
llm = OpenAILLM(model="gpt-4-1106-preview")      # Specific version

# GPT-3.5 Models (Cost-effective)
llm = OpenAILLM(model="gpt-3.5-turbo")           # Standard
llm = OpenAILLM(model="gpt-3.5-turbo-16k")       # Larger context
```

### OpenAI-Specific Features

#### Function Calling

```python
# OpenAI's native function calling
llm = OpenAILLM(
    model="gpt-4",
    use_function_calling=True  # Enable for tool usage
)

# Works seamlessly with Kryon tools
@tool
def get_weather(city: str) -> str:
    """Get weather information for a city."""
    # Your weather API logic
    return f"Weather in {city}: Sunny, 25°C"

agent = Agent(name="WeatherAgent", llm=llm, tools=[get_weather])
```

#### Response Format Control

```python
llm = OpenAILLM(
    model="gpt-4",
    response_format={"type": "json_object"}  # Force JSON responses
)
```

### Cost Optimization

```python
# Use GPT-3.5 for simple tasks
cheap_llm = OpenAILLM(
    model="gpt-3.5-turbo",
    max_tokens=500,      # Limit response length
    temperature=0.1      # More deterministic = fewer retries needed
)

# Use GPT-4 only for complex reasoning
smart_llm = OpenAILLM(model="gpt-4-turbo-preview")

# Switch based on task complexity
def get_llm_for_task(task_complexity):
    if task_complexity == "simple":
        return cheap_llm
    else:
        return smart_llm
```

## Claude Integration

### Configuration Options

```python
from Kryon.llms import ClaudeLLM

# Basic setup
llm = ClaudeLLM(
    api_key="sk-ant-your-key",
    model="claude-3-sonnet-20240229",
    max_tokens=1000
)

# Advanced configuration
llm = ClaudeLLM(
    api_key="sk-ant-your-key",
    model="claude-3-opus-20240229",
    max_tokens=4000,
    temperature=0.7,
    timeout=120,
    max_retries=3
)
```

### Available Models

```python
# Claude 3 Models
llm = ClaudeLLM(model="claude-3-opus-20240229")      # Most capable
llm = ClaudeLLM(model="claude-3-sonnet-20240229")    # Balanced
llm = ClaudeLLM(model="claude-3-haiku-20240307")     # Fast and efficient

# Legacy Models (if available)
llm = ClaudeLLM(model="claude-2.1")
llm = ClaudeLLM(model="claude-instant-1.2")
```

### Claude-Specific Features

#### System Messages

```python
llm = ClaudeLLM(
    model="claude-3-sonnet-20240229",
    system_message="You are a helpful AI assistant specialized in code review. Always provide constructive feedback and suggest improvements."
)
```

#### Long Context Handling

```python
# Claude excels at long context
llm = ClaudeLLM(
    model="claude-3-opus-20240229",
    max_tokens=4000  # Can handle very long conversations
)

# Great for document analysis
agent = Agent(
    name="DocumentAnalyzer",
    llm=llm,
    system_prompt="Analyze documents thoroughly and provide detailed insights."
)
```

### Best Practices for Claude

```python
# ✅ Good: Leverage Claude's analytical strengths
tasks = [
    "Analyze this code for security vulnerabilities",
    "Review this document for inconsistencies", 
    "Explain complex concepts in simple terms"
]

# ✅ Good: Use appropriate context length
llm = ClaudeLLM(
    model="claude-3-sonnet-20240229",
    max_tokens=2000  # Sufficient for most responses
)

# ❌ Avoid: Very short responses (underutilizes Claude's capabilities)
llm = ClaudeLLM(max_tokens=50)  # Too restrictive
```

## Gemini Integration

### Configuration Options

```python
from Kryon.llms import GeminiLLM

# Basic setup
llm = GeminiLLM(
    api_key="your-google-api-key",
    model="gemini-pro"
)

# Advanced configuration
llm = GeminiLLM(
    api_key="your-google-api-key",
    model="gemini-pro",
    temperature=0.9,
    max_tokens=2000,
    timeout=60,
    safety_settings={
        "HARASSMENT": "BLOCK_NONE",
        "HATE_SPEECH": "BLOCK_ONLY_HIGH"
    }
)
```

### Available Models

```python
# Current Models
llm = GeminiLLM(model="gemini-pro")              # General purpose
llm = GeminiLLM(model="gemini-pro-vision")      # Multimodal (if supported)

# Future models (check availability)
llm = GeminiLLM(model="gemini-ultra")           # Most advanced (when available)
```

### Gemini-Specific Features

#### Fast Response Times

```python
# Gemini is optimized for speed
fast_llm = GeminiLLM(
    model="gemini-pro",
    temperature=0.5,
    max_tokens=1000
)

# Great for real-time applications
agent = Agent(
    name="FastResponder",
    llm=fast_llm,
    system_prompt="Provide quick, concise responses."
)
```

#### Safety Settings

```python
llm = GeminiLLM(
    model="gemini-pro",
    safety_settings={
        "HARASSMENT": "BLOCK_MEDIUM_AND_ABOVE",
        "HATE_SPEECH": "BLOCK_MEDIUM_AND_ABOVE", 
        "SEXUALLY_EXPLICIT": "BLOCK_MEDIUM_AND_ABOVE",
        "DANGEROUS_CONTENT": "BLOCK_MEDIUM_AND_ABOVE"
    }
)
```

### Best Practices for Gemini

```python
# ✅ Good: Leverage speed for interactive applications
@tool
def quick_calculation(expression: str) -> str:
    """Perform quick mathematical calculations."""
    # Fast computation
    return f"Result: {eval(expression)}"

agent = Agent(
    name="Calculator",
    llm=GeminiLLM(model="gemini-pro"),
    tools=[quick_calculation]
)

# ✅ Good: Use for high-volume, simple tasks
gemini_agent = Agent(
    name="DataProcessor",
    llm=GeminiLLM(model="gemini-pro", temperature=0.1)
)
```

## Groq Integration

### Configuration Options

```python
from Kryon.llms import GroqLLM

# Basic setup
llm = GroqLLM(
    api_key="gsk_your-groq-key",
    model="mixtral-8x7b-32768"
)

# Advanced configuration
llm = GroqLLM(
    api_key="gsk_your-groq-key", 
    model="llama2-70b-4096",
    temperature=0.7,
    max_tokens=1000,
    timeout=30,
    max_retries=5
)
```

### Available Models

```python
# Mixtral Models (Recommended)
llm = GroqLLM(model="mixtral-8x7b-32768")        # High quality, large context

# Llama2 Models  
llm = GroqLLM(model="llama2-70b-4096")           # Very capable
llm = GroqLLM(model="llama2-7b-2048")            # Fast, smaller context

# Gemma Models
llm = GroqLLM(model="gemma-7b-it")               # Efficient instruction following
```

### Groq-Specific Features

#### Ultra-Fast Inference

```python
# Groq's hardware acceleration provides exceptional speed
ultra_fast_llm = GroqLLM(
    model="mixtral-8x7b-32768",
    temperature=0.1,  # Low temperature for consistency
    max_tokens=500    # Quick responses
)

# Perfect for real-time applications
agent = Agent(
    name="RealTimeAgent",
    llm=ultra_fast_llm,
    system_prompt="Provide instant, accurate responses."
)
```

#### High Throughput Applications

```python
# Handle many requests efficiently
def process_batch_requests(requests):
    groq_llm = GroqLLM(model="mixtral-8x7b-32768")
    agent = Agent(name="BatchProcessor", llm=groq_llm)
    
    results = []
    for request in requests:
        result = agent.run_task(request)
        results.append(result)
    
    return results

# Process hundreds of requests quickly
batch_results = process_batch_requests(user_requests)
```

### Best Practices for Groq

```python
# ✅ Good: Leverage speed for high-volume processing
groq_agent = Agent(
    name="VolumeProcessor",
    llm=GroqLLM(
        model="mixtral-8x7b-32768",
        temperature=0.2,    # Consistent outputs
        max_tokens=800      # Reasonable response length
    )
)

# ✅ Good: Use for latency-sensitive applications
real_time_llm = GroqLLM(
    model="llama2-7b-2048",  # Fastest model
    max_tokens=200           # Quick responses
)
```

## Advanced LLM Patterns

### LLM Routing Based on Task Type

```python
from Kryon.llms import OpenAILLM, ClaudeLLM, GeminiLLM, GroqLLM

class LLMRouter:
    def __init__(self):
        self.openai = OpenAILLM(model="gpt-4")
        self.claude = ClaudeLLM(model="claude-3-sonnet-20240229")
        self.gemini = GeminiLLM(model="gemini-pro")
        self.groq = GroqLLM(model="mixtral-8x7b-32768")
    
    def get_llm_for_task(self, task_type):
        routing_map = {
            "creative_writing": self.claude,    # Best for creative tasks
            "code_analysis": self.claude,       # Excellent at code review
            "quick_question": self.gemini,      # Fast responses
            "complex_reasoning": self.openai,   # GPT-4 for hard problems
            "batch_processing": self.groq,      # High throughput
            "mathematical": self.openai,        # Strong math capabilities
        }
        return routing_map.get(task_type, self.openai)

# Usage
router = LLMRouter()

# Different agents for different purposes
creative_agent = Agent(
    name="CreativeWriter",
    llm=router.get_llm_for_task("creative_writing")
)

analysis_agent = Agent(
    name="CodeAnalyzer", 
    llm=router.get_llm_for_task("code_analysis")
)
```

### Fallback LLM Strategy

```python
class FallbackLLM:
    def __init__(self):
        self.primary = OpenAILLM(model="gpt-4")
        self.secondary = ClaudeLLM(model="claude-3-sonnet-20240229") 
        self.tertiary = GroqLLM(model="mixtral-8x7b-32768")
    
    def generate(self, messages, **kwargs):
        llms = [self.primary, self.secondary, self.tertiary]
        
        for i, llm in enumerate(llms):
            try:
                return llm.generate(messages, **kwargs)
            except Exception as e:
                print(f"LLM {i+1} failed: {e}")
                if i == len(llms) - 1:  # Last LLM
                    raise e
                continue

# Usage with agent
fallback_llm = FallbackLLM()
reliable_agent = Agent(name="ReliableAgent", llm=fallback_llm)
```

### Cost-Aware LLM Selection

```python
class CostAwareLLM:
    def __init__(self):
        # Cost per 1K tokens (approximate)
        self.llms = {
            "gpt-4": {"llm": OpenAILLM(model="gpt-4"), "cost": 0.06},
            "gpt-3.5": {"llm": OpenAILLM(model="gpt-3.5-turbo"), "cost": 0.002},
            "claude-3": {"llm": ClaudeLLM(model="claude-3-sonnet-20240229"), "cost": 0.015},
            "gemini": {"llm": GeminiLLM(model="gemini-pro"), "cost": 0.001},
            "groq": {"llm": GroqLLM(model="mixtral-8x7b-32768"), "cost": 0.0006}
        }
    
    def get_llm_for_budget(self, max_cost_per_1k_tokens):
        affordable_llms = [
            (name, data) for name, data in self.llms.items()
            if data["cost"] <= max_cost_per_1k_tokens
        ]
        
        if not affordable_llms:
            # Return cheapest option
            return min(self.llms.values(), key=lambda x: x["cost"])["llm"]
        
        # Return most capable within budget
        return max(affordable_llms, key=lambda x: x[1]["cost"])[1]["llm"]

# Usage
cost_aware = CostAwareLLM()

# Budget-conscious agent
budget_agent = Agent(
    name="BudgetAgent",
    llm=cost_aware.get_llm_for_budget(0.01)  # Max 1 cent per 1K tokens
)
```

### Performance Monitoring

```python
import time
from functools import wraps

def monitor_llm_performance(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        try:
            result = func(*args, **kwargs)
            success = True
            error = None
        except Exception as e:
            result = None
            success = False
            error = str(e)
        
        end_time = time.time()
        duration = end_time - start_time
        
        # Log performance metrics
        print(f"LLM Call: {func.__name__}")
        print(f"Duration: {duration:.2f}s")
        print(f"Success: {success}")
        if error:
            print(f"Error: {error}")
        
        if result:
            return result
        else:
            raise Exception(error)
    
    return wrapper

# Apply to LLM classes
class MonitoredOpenAILLM(OpenAILLM):
    @monitor_llm_performance
    def generate(self, *args, **kwargs):
        return super().generate(*args, **kwargs)

# Usage
monitored_llm = MonitoredOpenAILLM(model="gpt-4")
agent = Agent(name="MonitoredAgent", llm=monitored_llm)
```

## Error Handling and Rate Limits

### Automatic Retry Logic

```python
from Kryon.llms import OpenAILLM
import time
import random

class RetryLLM(OpenAILLM):
    def __init__(self, *args, **kwargs):
        self.max_retries = kwargs.pop('max_retries', 3)
        self.base_delay = kwargs.pop('base_delay', 1)
        super().__init__(*args, **kwargs)
    
    def generate(self, messages, **kwargs):
        for attempt in range(self.max_retries):
            try:
                return super().generate(messages, **kwargs)
            except Exception as e:
                if attempt == self.max_retries - 1:
                    raise e
                
                # Exponential backoff with jitter
                delay = self.base_delay * (2 ** attempt) + random.uniform(0, 1)
                print(f"Attempt {attempt + 1} failed: {e}. Retrying in {delay:.2f}s...")
                time.sleep(delay)

# Usage
robust_llm = RetryLLM(
    model="gpt-4",
    max_retries=5,
    base_delay=2
)
```

### Rate Limit Handling

```python
import time
from threading import Lock

class RateLimitedLLM:
    def __init__(self, base_llm, requests_per_minute=60):
        self.base_llm = base_llm
        self.requests_per_minute = requests_per_minute
        self.min_interval = 60.0 / requests_per_minute
        self.last_request_time = 0
        self.lock = Lock()
    
    def generate(self, messages, **kwargs):
        with self.lock:
            current_time = time.time()
            time_since_last = current_time - self.last_request_time
            
            if time_since_last < self.min_interval:
                sleep_time = self.min_interval - time_since_last
                print(f"Rate limiting: sleeping {sleep_time:.2f}s")
                time.sleep(sleep_time)
            
            self.last_request_time = time.time()
            return self.base_llm.generate(messages, **kwargs)

# Usage
base_llm = OpenAILLM(model="gpt-3.5-turbo")
rate_limited_llm = RateLimitedLLM(base_llm, requests_per_minute=30)

agent = Agent(name="RateLimitedAgent", llm=rate_limited_llm)
```

## Custom LLM Integration

### Creating a Custom LLM

```python
from Kryon.llms.base import BaseLLM
import requests

class CustomLLM(BaseLLM):
    def __init__(self, api_endpoint, api_key, model_name):
        self.api_endpoint = api_endpoint
        self.api_key = api_key
        self.model_name = model_name
    
    def generate(self, messages, **kwargs):
        """
        Generate response from custom LLM API.
        
        Args:
            messages: List of message dictionaries
            **kwargs: Additional generation parameters
            
        Returns:
            Generated response string
        """
        # Convert messages to your API format
        payload = {
            "model": self.model_name,
            "messages": messages,
            "temperature": kwargs.get("temperature", 0.7),
            "max_tokens": kwargs.get("max_tokens", 1000)
        }
        
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        response = requests.post(
            self.api_endpoint,
            json=payload,
            headers=headers,
            timeout=kwargs.get("timeout", 60)
        )
        
        if response.status_code != 200:
            raise Exception(f"API request failed: {response.status_code} - {response.text}")
        
        result = response.json()
        return result["choices"][0]["message"]["content"]

# Usage
custom_llm = CustomLLM(
    api_endpoint="https://api.your-llm-provider.com/v1/chat/completions",
    api_key="your-api-key",
    model_name="your-custom-model"
)

agent = Agent(name="CustomAgent", llm=custom_llm)
```

### LLM with Local Models

```python
class LocalLLM(BaseLLM):
    def __init__(self, model_path, **kwargs):
        # Initialize your local model (e.g., with transformers, llama.cpp, etc.)
        self.model_path = model_path
        self.kwargs = kwargs
        self._load_model()
    
    def _load_model(self):
        # Load your local model
        # This is pseudocode - adapt to your model library
        from your_model_library import Model
        self.model = Model.load(self.model_path, **self.kwargs)
    
    def generate(self, messages, **kwargs):
        # Convert messages to model input format
        prompt = self._messages_to_prompt(messages)
        
        # Generate response
        response = self.model.generate(
            prompt,
            max_length=kwargs.get("max_tokens", 1000),
            temperature=kwargs.get("temperature", 0.7),
            do_sample=True
        )
        
        return response
    
    def _messages_to_prompt(self, messages):
        # Convert OpenAI-style messages to your model's prompt format
        prompt = ""
        for message in messages:
            role = message["role"]
            content = message["content"]
            
            if role == "system":
                prompt += f"System: {content}\n"
            elif role == "user":
                prompt += f"Human: {content}\n"
            elif role == "assistant":
                prompt += f"Assistant: {content}\n"
        
        prompt += "Assistant: "
        return prompt

# Usage
local_llm = LocalLLM(model_path="path/to/your/model")
agent = Agent(name="LocalAgent", llm=local_llm)
```

## LLM Comparison and Benchmarking

### Response Quality Comparison

```python
def compare_llm_responses(prompt, llms):
    """Compare responses from multiple LLMs."""
    results = {}
    
    for name, llm in llms.items():
        try:
            start_time = time.time()
            response = llm.generate([{"role": "user", "content": prompt}])
            end_time = time.time()
            
            results[name] = {
                "response": response,
                "duration": end_time - start_time,
                "success": True,
                "error": None
            }
        except Exception as e:
            results[name] = {
                "response": None,
                "duration": 0,
                "success": False,
                "error": str(e)
            }
    
    return results

# Usage
llms_to_compare = {
    "GPT-4": OpenAILLM(model="gpt-4"),
    "Claude-3": ClaudeLLM(model="claude-3-sonnet-20240229"),
    "Gemini": GeminiLLM(model="gemini-pro"),
    "Groq": GroqLLM(model="mixtral-8x7b-32768")
}

comparison = compare_llm_responses(
    "Explain quantum computing in simple terms",
    llms_to_compare
)

for llm_name, result in comparison.items():
    print(f"\n=== {llm_name} ===")
    if result["success"]:
        print(f"Duration: {result['duration']:.2f}s")
        print(f"Response: {result['response'][:200]}...")
    else:
        print(f"Error: {result['error']}")
```

### Performance Benchmarking

```python
import statistics

def benchmark_llm_performance(llm, test_prompts, iterations=3):
    """Benchmark LLM performance across multiple metrics."""
    results = {
        "response_times": [],
        "success_rate": 0,
        "average_tokens": 0,
        "errors": []
    }
    
    successful_calls = 0
    total_tokens = 0
    
    for prompt in test_prompts:
        for i in range(iterations):
            try:
                start_time = time.time()
                response = llm.generate([{"role": "user", "content": prompt}])
                end_time = time.time()
                
                duration = end_time - start_time
                results["response_times"].append(duration)
                
                # Rough token estimation (words * 1.3)
                token_count = len(response.split()) * 1.3
                total_tokens += token_count
                
                successful_calls += 1
                
            except Exception as e:
                results["errors"].append(str(e))
    
    total_calls = len(test_prompts) * iterations
    results["success_rate"] = (successful_calls / total_calls) * 100
    results["average_response_time"] = statistics.mean(results["response_times"])
    results["median_response_time"] = statistics.median(results["response_times"])
    results["average_tokens"] = total_tokens / max(successful_calls, 1)
    
    return results

# Usage
test_prompts = [
    "What is artificial intelligence?",
    "Explain the benefits of renewable energy.",
    "Write a short story about a robot.",
    "Solve this math problem: 2x + 5 = 15",
    "Summarize the concept of machine learning."
]

benchmark_results = benchmark_llm_performance(
    OpenAILLM(model="gpt-3.5-turbo"),
    test_prompts,
    iterations=3
)

print(f"Success Rate: {benchmark_results['success_rate']:.1f}%")
print(f"Average Response Time: {benchmark_results['average_response_time']:.2f}s")
print(f"Median Response Time: {benchmark_results['median_response_time']:.2f}s")
print(f"Average Tokens per Response: {benchmark_results['average_tokens']:.0f}")
print(f"Errors: {len(benchmark_results['errors'])}")
```

## Best Practices Summary

### Model Selection Guidelines

```python
# Choose based on your requirements:

# 🎯 For maximum quality and complex reasoning
llm = OpenAILLM(model="gpt-4")

# 💰 For cost-effective general purpose
llm = OpenAILLM(model="gpt-3.5-turbo")

# 🔍 For code analysis and content review
llm = ClaudeLLM(model="claude-3-sonnet-20240229")

# ⚡ For speed and real-time applications
llm = GeminiLLM(model="gemini-pro")
# or
llm = GroqLLM(model="mixtral-8x7b-32768")

# 📊 For high-volume batch processing
llm = GroqLLM(model="llama2-70b-4096")
```

### Configuration Best Practices

```python
# ✅ Good: Environment-based configuration
import os
from dotenv import load_dotenv

load_dotenv()

llm = OpenAILLM(
    api_key=os.getenv("OPENAI_API_KEY"),
    model="gpt-4",
    temperature=0.7,
    max_tokens=2000,
    timeout=60,
    max_retries=3
)

# ✅ Good: Reasonable timeouts and retries
llm = ClaudeLLM(
    model="claude-3-sonnet-20240229",
    timeout=120,     # Allow time for complex responses
    max_retries=3    # Handle transient failures
)

# ❌ Bad: Hardcoded API keys
llm = OpenAILLM(api_key="sk-hardcoded-key")  # Never do this

# ❌ Bad: Unreasonable configurations
llm = OpenAILLM(
    max_tokens=10,     # Too restrictive
    timeout=5,         # Too short for complex requests
    temperature=2.0    # Outside valid range
)
```

### Error Handling Patterns

```python
# ✅ Good: Graceful error handling
def create_robust_agent():
    try:
        llm = OpenAILLM(model="gpt-4")
    except Exception as e:
        print(f"GPT-4 failed, falling back to GPT-3.5: {e}")
        llm = OpenAILLM(model="gpt-3.5-turbo")
    
    return Agent(name="RobustAgent", llm=llm)

# ✅ Good: Validate API keys
def validate_llm_setup():
    required_keys = {
        "OPENAI_API_KEY": OpenAILLM,
        "ANTHROPIC_API_KEY": ClaudeLLM,
        "GOOGLE_API_KEY": GeminiLLM,
        "GROQ_API_KEY": GroqLLM
    }
    
    available_llms = {}
    for key, llm_class in required_keys.items():
        api_key = os.getenv(key)
        if api_key:
            try:
                llm = llm_class(api_key=api_key)
                # Test with a simple call
                llm.generate([{"role": "user", "content": "Hello"}])
                available_llms[key] = llm
            except Exception as e:
                print(f"{key} validation failed: {e}")
    
    return available_llms

available_llms = validate_llm_setup()
```

This comprehensive guide should help you effectively use all LLM integrations in the Kryon framework. Choose the right provider for your specific use case and follow the best practices for optimal performance.