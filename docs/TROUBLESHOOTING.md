# Troubleshooting Guide - Kryon AI Agent Framework

This guide helps you diagnose and resolve common issues with the Kryon framework.

## Installation Issues

### Import Errors

#### Problem: `ModuleNotFoundError: No module named 'Kryon'`

```bash
# Check if Kryon is installed
pip list | grep Kryon

# If not found, install it
pip install -e .

# Or install from source
cd /path/to/kryon
python setup.py install
```

#### Problem: Import errors for specific modules

```python
# Test individual imports
try:
    from Kryon import Agent
    print("✅ Agent import successful")
except ImportError as e:
    print(f"❌ Agent import failed: {e}")

try:
    from Kryon.llms import OpenAILLM
    print("✅ LLM imports successful")
except ImportError as e:
    print(f"❌ LLM import failed: {e}")

try:
    from Kryon.Database import LocalMemory
    print("✅ Database imports successful") 
except ImportError as e:
    print(f"❌ Database import failed: {e}")
```

### Dependency Issues

#### Problem: Missing required dependencies

```bash
# Check Python version (requires 3.7+)
python --version

# Install all dependencies
pip install -r requirements.txt

# Individual dependency installation
pip install openai anthropic google-generativeai groq
pip install pymongo pinecone-client chromadb
```

#### Problem: Version conflicts

```bash
# Check for conflicts
pip check

# Create clean environment
python -m venv kryon_env
source kryon_env/bin/activate  # On Windows: kryon_env\Scripts\activate
pip install --upgrade pip
pip install -e .
```

## Agent Configuration Issues

### LLM Connection Problems

#### Problem: OpenAI API errors

```python
import os
from Kryon.llms import OpenAILLM

# Debug OpenAI connection
def debug_openai():
    api_key = os.getenv("OPENAI_API_KEY")
    
    if not api_key:
        print("❌ OPENAI_API_KEY environment variable not set")
        return
    
    if not api_key.startswith("sk-"):
        print("❌ Invalid OpenAI API key format")
        return
    
    try:
        llm = OpenAILLM(api_key=api_key, model="gpt-3.5-turbo")
        response = llm.generate([{"role": "user", "content": "Hello"}])
        print("✅ OpenAI connection successful")
        print(f"Response: {response[:50]}...")
    except Exception as e:
        print(f"❌ OpenAI connection failed: {e}")

debug_openai()
```

#### Problem: Claude API errors

```python
def debug_claude():
    api_key = os.getenv("ANTHROPIC_API_KEY")
    
    if not api_key:
        print("❌ ANTHROPIC_API_KEY environment variable not set")
        return
    
    if not api_key.startswith("sk-ant-"):
        print("❌ Invalid Claude API key format")
        return
    
    try:
        from Kryon.llms import ClaudeLLM
        llm = ClaudeLLM(api_key=api_key)
        response = llm.generate([{"role": "user", "content": "Hello"}])
        print("✅ Claude connection successful")
    except Exception as e:
        print(f"❌ Claude connection failed: {e}")

debug_claude()
```

#### Problem: Rate limiting issues

```python
# Check rate limits
def check_rate_limits():
    from Kryon.llms import OpenAILLM
    import time
    
    llm = OpenAILLM(model="gpt-3.5-turbo")
    
    # Test rapid requests
    for i in range(5):
        try:
            start = time.time()
            response = llm.generate([{"role": "user", "content": f"Test {i}"}])
            duration = time.time() - start
            print(f"Request {i+1}: {duration:.2f}s - Success")
        except Exception as e:
            print(f"Request {i+1}: Failed - {e}")
        
        time.sleep(1)  # Add delay to avoid rate limits

check_rate_limits()
```

### Memory Backend Issues

#### Problem: LocalMemory file permissions

```python
def debug_local_memory():
    import os
    from Kryon.Database import LocalMemory
    
    test_path = "test_memory.json"
    
    try:
        # Test file creation
        memory = LocalMemory(file_path=test_path)
        
        # Test write
        result = memory.add("Test content", "test", "normal")
        print(f"✅ LocalMemory write: {result}")
        
        # Test read
        entries = memory.search_content("Test", limit=1)
        print(f"✅ LocalMemory read: {len(entries)} entries")
        
        # Cleanup
        if os.path.exists(test_path):
            os.remove(test_path)
        
    except Exception as e:
        print(f"❌ LocalMemory failed: {e}")
        
        # Check directory permissions
        current_dir = os.getcwd()
        if not os.access(current_dir, os.W_OK):
            print(f"❌ No write permission in {current_dir}")

debug_local_memory()
```

#### Problem: MongoDB connection issues

```python
def debug_mongo_memory():
    try:
        from pymongo import MongoClient
        from Kryon.Database import MongoMemory
        
        # Test MongoDB connection
        client = MongoClient("mongodb://localhost:27017", serverSelectionTimeoutMS=5000)
        client.server_info()
        print("✅ MongoDB server accessible")
        
        # Test MongoMemory
        memory = MongoMemory()
        result = memory.add("Test content", "test", "normal")
        print(f"✅ MongoMemory working: {result}")
        
    except ImportError:
        print("❌ pymongo not installed: pip install pymongo")
    except Exception as e:
        print(f"❌ MongoDB connection failed: {e}")
        print("💡 Solutions:")
        print("   - Start MongoDB: mongod")
        print("   - Check connection string")
        print("   - Verify MongoDB is running on port 27017")

debug_mongo_memory()
```

#### Problem: Vector memory issues

```python
def debug_vector_memory():
    import os
    
    # Check API keys
    openai_key = os.getenv("OPENAI_API_KEY")
    pinecone_key = os.getenv("PINECONE_API_KEY")
    
    print(f"OpenAI API Key: {'✅' if openai_key else '❌'}")
    print(f"Pinecone API Key: {'✅' if pinecone_key else '❌'}")
    
    if not openai_key:
        print("❌ OPENAI_API_KEY required for embeddings")
        return
    
    try:
        # Test ChromaDB (doesn't require Pinecone)
        from Kryon.Database import VectorMemory
        
        memory = VectorMemory(
            provider="chroma",
            persist_directory="./test_vectors",
            openai_api_key=openai_key
        )
        
        result = memory.add("Test vector content", "test", "normal")
        print(f"✅ VectorMemory (ChromaDB) working: {result}")
        
        # Cleanup
        import shutil
        if os.path.exists("./test_vectors"):
            shutil.rmtree("./test_vectors")
        
    except ImportError as e:
        print(f"❌ Vector dependencies missing: {e}")
        print("💡 Install: pip install chromadb openai")
    except Exception as e:
        print(f"❌ VectorMemory failed: {e}")

debug_vector_memory()
```

## Tool Execution Problems

### Tool Import Issues

```python
def debug_tools():
    from Kryon.core.tool import tool
    
    # Test tool decorator
    try:
        @tool
        def test_tool(input_data: str) -> str:
            """Test tool function."""
            return f"Processed: {input_data}"
        
        # Test tool execution
        result = test_tool("hello")
        print(f"✅ Tool execution: {result}")
        
        # Check tool metadata
        print(f"Tool name: {test_tool.__name__}")
        print(f"Tool doc: {test_tool.__doc__}")
        
    except Exception as e:
        print(f"❌ Tool creation failed: {e}")

debug_tools()
```

### Predefined Tool Issues

```python
def debug_predefined_tools():
    try:
        from Kryon.core.predefined_tools import search_web, llm_summarize
        
        # Test search_web
        try:
            result = search_web("Python programming")
            print("✅ search_web available")
        except Exception as e:
            print(f"⚠️ search_web issue: {e}")
        
        # Test llm_summarize  
        try:
            result = llm_summarize("This is a test summary")
            print("✅ llm_summarize available")
        except Exception as e:
            print(f"⚠️ llm_summarize issue: {e}")
            
    except ImportError as e:
        print(f"❌ Predefined tools import failed: {e}")

debug_predefined_tools()
```

## Runtime Issues

### Performance Problems

#### Problem: Slow agent responses

```python
import time

def benchmark_agent_performance():
    from Kryon import Agent
    from Kryon.llms import OpenAILLM
    
    # Test with different configurations
    configs = [
        {"model": "gpt-3.5-turbo", "name": "Fast"},
        {"model": "gpt-4", "name": "Smart"},
    ]
    
    for config in configs:
        try:
            llm = OpenAILLM(model=config["model"])
            agent = Agent(name=f"TestAgent_{config['name']}", llm=llm)
            
            start_time = time.time()
            result = agent.run_task("What is 2+2?")
            duration = time.time() - start_time
            
            print(f"✅ {config['name']} ({config['model']}): {duration:.2f}s")
            
        except Exception as e:
            print(f"❌ {config['name']} failed: {e}")

benchmark_agent_performance()
```

#### Problem: Memory usage issues

```python
def monitor_memory_usage():
    import psutil
    import os
    from Kryon import Agent
    from Kryon.llms import OpenAILLM
    from Kryon.Database import LocalMemory
    
    process = psutil.Process(os.getpid())
    
    def get_memory_mb():
        return process.memory_info().rss / 1024 / 1024
    
    print(f"Initial memory: {get_memory_mb():.1f} MB")
    
    # Create agent
    llm = OpenAILLM(model="gpt-3.5-turbo")
    memory = LocalMemory(max_entries=1000)
    agent = Agent(name="MemoryTestAgent", llm=llm, memory_backends={"local": memory})
    
    print(f"After agent creation: {get_memory_mb():.1f} MB")
    
    # Add many memory entries
    for i in range(100):
        memory.add(f"Test entry {i}", "test", "normal")
    
    print(f"After 100 entries: {get_memory_mb():.1f} MB")
    
    # Check memory analytics
    analytics = agent.get_memory_analytics()
    print(f"Memory entries: {analytics}")

monitor_memory_usage()
```

### Common Runtime Errors

#### Problem: "Agent not responding"

```python
def debug_agent_response():
    from Kryon import Agent
    from Kryon.llms import OpenAILLM
    
    try:
        llm = OpenAILLM(model="gpt-3.5-turbo", timeout=30)  # Add timeout
        agent = Agent(name="DebugAgent", llm=llm)
        
        # Test simple task
        print("Testing simple task...")
        result = agent.run_task("Say hello")
        print(f"✅ Agent responded: {result[:50]}...")
        
        # Test with tools
        print("Testing with tools...")
        agent_with_tools = Agent(
            name="ToolAgent", 
            llm=llm, 
            tools=["search_web"]
        )
        
        result = agent_with_tools.run_task("What is today's date?")
        print(f"✅ Agent with tools responded: {result[:50]}...")
        
    except Exception as e:
        print(f"❌ Agent response failed: {e}")
        print("💡 Check:")
        print("   - Internet connection")
        print("   - API key validity")
        print("   - LLM service status")

debug_agent_response()
```

#### Problem: JSON parsing errors

```python
def debug_json_errors():
    import json
    
    # Test JSON handling
    test_cases = [
        '{"valid": "json"}',
        '{"invalid": json}',  # Invalid JSON
        '',  # Empty string
        'Not JSON at all'
    ]
    
    for i, test_json in enumerate(test_cases):
        try:
            parsed = json.loads(test_json)
            print(f"✅ Test {i+1}: Valid JSON")
        except json.JSONDecodeError as e:
            print(f"❌ Test {i+1}: Invalid JSON - {e}")
        except Exception as e:
            print(f"❌ Test {i+1}: Unexpected error - {e}")

debug_json_errors()
```

## Environment and Configuration Issues

### Environment Variables

```python
def check_environment():
    import os
    
    required_vars = {
        "OPENAI_API_KEY": "OpenAI API access",
        "ANTHROPIC_API_KEY": "Claude API access", 
        "GOOGLE_API_KEY": "Gemini API access",
        "GROQ_API_KEY": "Groq API access"
    }
    
    optional_vars = {
        "PINECONE_API_KEY": "Pinecone vector database",
        "MONGODB_URI": "MongoDB connection"
    }
    
    print("📋 Required Environment Variables:")
    for var, description in required_vars.items():
        value = os.getenv(var)
        status = "✅" if value else "❌"
        masked = f"{value[:8]}..." if value else "Not set"
        print(f"   {status} {var}: {masked} ({description})")
    
    print("\n📋 Optional Environment Variables:")
    for var, description in optional_vars.items():
        value = os.getenv(var)
        status = "✅" if value else "⚪"
        masked = f"{value[:8]}..." if value else "Not set"
        print(f"   {status} {var}: {masked} ({description})")
    
    # Check .env file
    env_file = ".env"
    if os.path.exists(env_file):
        print(f"\n✅ .env file found: {env_file}")
    else:
        print("\n⚪ No .env file found (optional)")

check_environment()
```

### Configuration Validation

```python
def validate_configuration():
    """Validate complete Kryon configuration."""
    
    print("🔍 Kryon Configuration Validation\n")
    
    # 1. Python version
    import sys
    print(f"Python version: {sys.version}")
    if sys.version_info >= (3, 7):
        print("✅ Python version compatible")
    else:
        print("❌ Python 3.7+ required")
    
    # 2. Package installation
    try:
        import Kryon
        print("✅ Kryon package installed")
    except ImportError:
        print("❌ Kryon package not found")
        return
    
    # 3. Dependencies
    deps = {
        "openai": "OpenAI integration",
        "anthropic": "Claude integration", 
        "google.generativeai": "Gemini integration",
        "groq": "Groq integration",
        "pymongo": "MongoDB support",
        "chromadb": "Vector database support",
        "requests": "HTTP requests"
    }
    
    print("\n📦 Dependencies:")
    for dep, desc in deps.items():
        try:
            __import__(dep)
            print(f"✅ {dep}: {desc}")
        except ImportError:
            print(f"⚪ {dep}: {desc} (optional)")
    
    # 4. Test basic functionality
    print("\n🧪 Basic Functionality Tests:")
    
    # Test Agent creation
    try:
        from Kryon import Agent
        from Kryon.llms import OpenAILLM
        
        llm = OpenAILLM(model="gpt-3.5-turbo")
        agent = Agent(name="TestAgent", llm=llm)
        print("✅ Agent creation successful")
    except Exception as e:
        print(f"❌ Agent creation failed: {e}")
    
    # Test memory backends
    try:
        from Kryon.Database import LocalMemory
        memory = LocalMemory(file_path="test.json")
        memory.add("test", "test", "normal")
        print("✅ LocalMemory working")
        
        import os
        if os.path.exists("test.json"):
            os.remove("test.json")
    except Exception as e:
        print(f"❌ Memory backend failed: {e}")
    
    print("\n🎉 Configuration validation complete!")

validate_configuration()
```

## Debugging Utilities

### Comprehensive System Check

```python
def system_health_check():
    """Complete system health check for Kryon."""
    
    print("🏥 Kryon System Health Check")
    print("=" * 50)
    
    # System info
    import platform
    import sys
    print(f"OS: {platform.system()} {platform.release()}")
    print(f"Python: {sys.version.split()[0]}")
    
    # Disk space
    import shutil
    total, used, free = shutil.disk_usage(".")
    print(f"Disk space: {free // (2**30)} GB free")
    
    # Memory
    try:
        import psutil
        memory = psutil.virtual_memory()
        print(f"RAM: {memory.available // (2**30)} GB available")
    except ImportError:
        print("RAM: Unable to check (psutil not installed)")
    
    # Network connectivity
    import urllib.request
    try:
        urllib.request.urlopen('https://api.openai.com', timeout=5)
        print("✅ Internet connectivity: OK")
    except:
        print("❌ Internet connectivity: Failed")
    
    # API endpoints
    endpoints = [
        "https://api.openai.com",
        "https://api.anthropic.com", 
        "https://generativelanguage.googleapis.com"
    ]
    
    print("\n🌐 API Endpoint Checks:")
    for endpoint in endpoints:
        try:
            urllib.request.urlopen(endpoint, timeout=5)
            print(f"✅ {endpoint}")
        except:
            print(f"❌ {endpoint}")
    
    # File permissions
    import os
    import tempfile
    
    test_file = os.path.join(tempfile.gettempdir(), "kryon_test.txt")
    try:
        with open(test_file, 'w') as f:
            f.write("test")
        os.remove(test_file)
        print("✅ File I/O permissions: OK")
    except:
        print("❌ File I/O permissions: Failed")
    
    print("\n" + "=" * 50)
    print("Health check complete!")

system_health_check()
```

### Debug Mode Agent

```python
class DebugAgent:
    """Agent wrapper with extensive debugging capabilities."""
    
    def __init__(self, agent):
        self.agent = agent
        self.debug_log = []
    
    def log(self, message, level="INFO"):
        import datetime
        timestamp = datetime.datetime.now().strftime("%H:%M:%S.%f")[:-3]
        log_entry = f"[{timestamp}] {level}: {message}"
        self.debug_log.append(log_entry)
        print(log_entry)
    
    def run_task(self, task):
        self.log(f"Starting task: {task}")
        
        try:
            # Pre-execution checks
            self.log("Checking agent configuration...")
            
            if not hasattr(self.agent, 'llm') or self.agent.llm is None:
                self.log("No LLM configured", "ERROR")
                return "Error: No LLM configured"
            
            self.log(f"LLM: {type(self.agent.llm).__name__}")
            
            if hasattr(self.agent, 'memory_backends'):
                self.log(f"Memory backends: {list(self.agent.memory_backends.keys())}")
            
            if hasattr(self.agent, 'tools') and self.agent.tools:
                self.log(f"Tools: {[tool.__name__ if hasattr(tool, '__name__') else str(tool) for tool in self.agent.tools]}")
            
            # Execute task
            self.log("Executing task...")
            import time
            start_time = time.time()
            
            result = self.agent.run_task(task)
            
            end_time = time.time()
            self.log(f"Task completed in {end_time - start_time:.2f} seconds")
            self.log(f"Result length: {len(str(result))} characters")
            
            return result
        
        except Exception as e:
            self.log(f"Task failed: {str(e)}", "ERROR")
            import traceback
            self.log(f"Traceback: {traceback.format_exc()}", "DEBUG")
            return f"Error: {str(e)}"
    
    def get_debug_log(self):
        return "\n".join(self.debug_log)
    
    def save_debug_log(self, filename="debug.log"):
        with open(filename, 'w') as f:
            f.write(self.get_debug_log())
        self.log(f"Debug log saved to {filename}")

# Usage example
def create_debug_agent():
    from Kryon import Agent
    from Kryon.llms import OpenAILLM
    
    try:
        llm = OpenAILLM(model="gpt-3.5-turbo")
        agent = Agent(name="TestAgent", llm=llm)
        debug_agent = DebugAgent(agent)
        
        # Test with debugging
        result = debug_agent.run_task("What is artificial intelligence?")
        
        # Save debug log
        debug_agent.save_debug_log("kryon_debug.log")
        
        return debug_agent
    except Exception as e:
        print(f"Failed to create debug agent: {e}")
        return None

# Run debug test
debug_agent = create_debug_agent()
```

## Getting Help

### Community Resources

- **GitHub Issues**: Report bugs and request features
- **Documentation**: Check the latest documentation
- **Examples**: Review example implementations

### Creating Bug Reports

```python
def generate_bug_report():
    """Generate a comprehensive bug report."""
    
    import sys
    import platform
    import os
    
    report = []
    report.append("# Kryon Bug Report")
    report.append(f"Generated: {datetime.datetime.now()}")
    report.append("")
    
    # System information
    report.append("## System Information")
    report.append(f"- OS: {platform.system()} {platform.release()}")
    report.append(f"- Python: {sys.version}")
    report.append(f"- Working Directory: {os.getcwd()}")
    report.append("")
    
    # Package versions
    report.append("## Package Versions")
    try:
        import pkg_resources
        installed_packages = [d for d in pkg_resources.working_set]
        kryon_related = [p for p in installed_packages if 'kryon' in str(p).lower()]
        
        for package in kryon_related:
            report.append(f"- {package}")
    except:
        report.append("- Unable to determine package versions")
    report.append("")
    
    # Environment variables (masked)
    report.append("## Environment Variables")
    env_vars = ["OPENAI_API_KEY", "ANTHROPIC_API_KEY", "GOOGLE_API_KEY", "GROQ_API_KEY"]
    for var in env_vars:
        value = os.getenv(var)
        if value:
            masked = f"{value[:8]}{'*' * (len(value) - 8)}"
            report.append(f"- {var}: {masked}")
        else:
            report.append(f"- {var}: Not set")
    report.append("")
    
    # Configuration test results
    report.append("## Configuration Tests")
    report.append("Run the following to generate test results:")
    report.append("```python")
    report.append("validate_configuration()")
    report.append("```")
    report.append("")
    
    # Placeholder for issue description
    report.append("## Issue Description")
    report.append("**What happened?**")
    report.append("[Describe the issue]")
    report.append("")
    report.append("**Expected behavior**")
    report.append("[Describe what you expected to happen]")
    report.append("")
    report.append("**Minimal code to reproduce**")
    report.append("```python")
    report.append("# Your code here")
    report.append("```")
    report.append("")
    report.append("**Error message (if any)**")
    report.append("```")
    report.append("[Paste error message here]")
    report.append("```")
    
    bug_report = "\n".join(report)
    
    # Save to file
    with open("bug_report.md", "w") as f:
        f.write(bug_report)
    
    print("✅ Bug report template generated: bug_report.md")
    print("Please fill in the issue details and submit to GitHub Issues")
    
    return bug_report

# Generate bug report template
generate_bug_report()
```

### Quick Fix Checklist

When encountering issues, try these steps in order:

1. **Check API Keys**
   ```bash
   echo $OPENAI_API_KEY
   ```

2. **Verify Installation**
   ```bash
   pip show Kryon
   pip check
   ```

3. **Test Basic Functionality**
   ```python
   from Kryon import Agent
   from Kryon.llms import OpenAILLM
   
   llm = OpenAILLM(model="gpt-3.5-turbo")
   agent = Agent(name="Test", llm=llm)
   print(agent.run_task("Hello"))
   ```

4. **Check Network Connectivity**
   ```python
   import requests
   response = requests.get("https://api.openai.com")
   print(f"Status: {response.status_code}")
   ```

5. **Clear Cache and Restart**
   ```bash
   pip cache purge
   python -c "import Kryon; print('OK')"
   ```

This troubleshooting guide should help you resolve most common issues with the Kryon framework. If problems persist, please create a detailed bug report using the template above.