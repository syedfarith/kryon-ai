# Advanced Tools Guide - Kryon AI Agent Framework

This guide covers the complete tools system in Kryon, including built-in tools, custom tool creation, advanced patterns, and best practices.

## Overview

Kryon's tools system allows agents to interact with the external world, perform computations, access APIs, and execute complex workflows. The framework provides both built-in tools and a flexible system for creating custom tools.

## Built-in Tools

### search_web - Web Search

Performs web searches and returns relevant results.

```python
from Kryon import Agent
from Kryon.llms import OpenAILLM

llm = OpenAILLM(model="gpt-4")
agent = Agent(name="SearchAgent", llm=llm, tools=["search_web"])

# The agent can now search the web
result = agent.run_task("Find the latest news about artificial intelligence")
```

#### Configuration Options

```python
# Custom search configuration (if supported by implementation)
from Kryon.core.predefined_tools import search_web

# Use search_web directly in tools
@tool
def enhanced_search(query: str) -> str:
    """Enhanced web search with filtering."""
    raw_results = search_web(query)
    # Add your filtering/processing logic
    return f"Processed results: {raw_results}"

agent = Agent(name="EnhancedSearchAgent", llm=llm, tools=[enhanced_search])
```

### llm_summarize - Text Summarization  

Summarizes long text using the agent's LLM.

```python
agent = Agent(name="SummaryAgent", llm=llm, tools=["llm_summarize"])

# Summarize long content
long_text = """
Very long article or document content here...
[Imagine this is a 5000-word article]
"""

result = agent.run_task(f"Please summarize this article: {long_text}")
```

#### Advanced Summarization

```python
@tool
def custom_summarize(text: str, summary_type: str = "bullet_points") -> str:
    """Custom summarization with different formats."""
    from Kryon.core.predefined_tools import llm_summarize
    
    if summary_type == "bullet_points":
        prompt = f"Summarize in bullet points: {text}"
    elif summary_type == "executive":
        prompt = f"Create an executive summary: {text}"
    elif summary_type == "technical":
        prompt = f"Create a technical summary focusing on key details: {text}"
    else:
        prompt = f"Summarize: {text}"
    
    return llm_summarize(prompt)

agent = Agent(name="CustomSummaryAgent", llm=llm, tools=[custom_summarize])
```

### explain - Concept Explanation

Provides detailed explanations of concepts, terms, or topics.

```python
agent = Agent(name="ExplainerAgent", llm=llm, tools=["explain"])

# Get explanations
result = agent.run_task("Explain quantum computing to someone with no physics background")
```

### chat_agent - Agent-to-Agent Communication

Enables communication between different agents.

```python
# Create specialized agents
search_agent = Agent(name="SearchSpecialist", llm=llm, tools=["search_web"])
analysis_agent = Agent(name="AnalysisSpecialist", llm=llm, tools=["explain", "llm_summarize"])

# Main coordinator agent with chat capability  
coordinator = Agent(name="Coordinator", llm=llm, tools=["chat_agent"])

# The coordinator can delegate tasks to other agents
result = coordinator.run_task("Research AI trends and provide a detailed analysis")
```

## Custom Tool Creation

### Basic Tool Creation

Use the `@tool` decorator to create custom tools:

```python
from Kryon.core.tool import tool

@tool
def calculate(expression: str) -> str:
    """
    Perform mathematical calculations.
    
    Args:
        expression: Mathematical expression to evaluate
        
    Returns:
        Result of the calculation
    """
    try:
        result = eval(expression)
        return f"Result: {result}"
    except Exception as e:
        return f"Error: {str(e)}"

@tool 
def get_current_time() -> str:
    """Get the current date and time."""
    import datetime
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# Use tools with agent
agent = Agent(
    name="CalculatorAgent",
    llm=llm,
    tools=[calculate, get_current_time]
)

result = agent.run_task("What is 25 * 4 + 10, and what time is it?")
```

### Advanced Tool Patterns

#### Tool with Multiple Parameters

```python
@tool
def send_email(recipient: str, subject: str, body: str, priority: str = "normal") -> str:
    """
    Send an email message.
    
    Args:
        recipient: Email address of the recipient
        subject: Email subject line
        body: Email body content
        priority: Email priority (low, normal, high)
        
    Returns:
        Confirmation message
    """
    # Email sending logic here
    print(f"Sending email to {recipient}")
    print(f"Subject: {subject}")
    print(f"Priority: {priority}")
    print(f"Body: {body[:50]}...")
    
    return f"Email sent successfully to {recipient}"

agent = Agent(name="EmailAgent", llm=llm, tools=[send_email])
```

#### Tool with Complex Return Types

```python
@tool
def analyze_data(data_source: str) -> str:
    """
    Analyze data from various sources.
    
    Args:
        data_source: Path to data file or data source identifier
        
    Returns:
        JSON string containing analysis results
    """
    import json
    import random
    
    # Simulate data analysis
    analysis_results = {
        "source": data_source,
        "total_records": random.randint(100, 10000),
        "average_value": round(random.uniform(10, 100), 2),
        "trend": random.choice(["increasing", "decreasing", "stable"]),
        "quality_score": round(random.uniform(0.7, 1.0), 2)
    }
    
    return json.dumps(analysis_results, indent=2)

agent = Agent(name="DataAnalyst", llm=llm, tools=[analyze_data])
```

#### Tool with Error Handling

```python
@tool
def file_operations(operation: str, file_path: str, content: str = "") -> str:
    """
    Perform file operations (read, write, delete).
    
    Args:
        operation: Type of operation (read, write, delete)
        file_path: Path to the file
        content: Content to write (for write operations)
        
    Returns:
        Result of the operation
    """
    import os
    
    try:
        if operation == "read":
            if not os.path.exists(file_path):
                return f"Error: File {file_path} does not exist"
            
            with open(file_path, 'r', encoding='utf-8') as f:
                file_content = f.read()
            return f"File content ({len(file_content)} characters):\n{file_content[:500]}..."
        
        elif operation == "write":
            os.makedirs(os.path.dirname(file_path), exist_ok=True)
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            return f"Successfully wrote {len(content)} characters to {file_path}"
        
        elif operation == "delete":
            if os.path.exists(file_path):
                os.remove(file_path)
                return f"Successfully deleted {file_path}"
            else:
                return f"File {file_path} does not exist"
        
        else:
            return f"Error: Unsupported operation '{operation}'. Use 'read', 'write', or 'delete'"
    
    except Exception as e:
        return f"Error performing {operation} on {file_path}: {str(e)}"

agent = Agent(name="FileManager", llm=llm, tools=[file_operations])
```

## API Integration Tools

### REST API Tool

```python
import requests
import json

@tool
def call_api(url: str, method: str = "GET", headers: str = "{}", data: str = "{}") -> str:
    """
    Make HTTP API calls.
    
    Args:
        url: API endpoint URL
        method: HTTP method (GET, POST, PUT, DELETE)
        headers: JSON string of headers
        data: JSON string of request body
        
    Returns:
        API response as formatted string
    """
    try:
        # Parse headers and data
        parsed_headers = json.loads(headers) if headers != "{}" else {}
        parsed_data = json.loads(data) if data != "{}" else {}
        
        # Make API call
        response = requests.request(
            method=method.upper(),
            url=url,
            headers=parsed_headers,
            json=parsed_data if method.upper() in ['POST', 'PUT'] else None,
            timeout=30
        )
        
        # Format response
        result = {
            "status_code": response.status_code,
            "headers": dict(response.headers),
            "body": response.text[:1000]  # Limit response size
        }
        
        return json.dumps(result, indent=2)
    
    except Exception as e:
        return f"API call failed: {str(e)}"

# Usage
api_agent = Agent(name="APIAgent", llm=llm, tools=[call_api])

# Example task
result = api_agent.run_task("""
Make a GET request to https://api.github.com/users/octocat 
and summarize the user information
""")
```

### Database Tool

```python
import sqlite3
import json

@tool
def query_database(query: str, db_path: str = "data.db") -> str:
    """
    Execute SQL queries on a SQLite database.
    
    Args:
        query: SQL query to execute
        db_path: Path to SQLite database file
        
    Returns:
        Query results as formatted string
    """
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Execute query
        cursor.execute(query)
        
        if query.strip().upper().startswith('SELECT'):
            # For SELECT queries, return results
            columns = [description[0] for description in cursor.description]
            rows = cursor.fetchall()
            
            results = []
            for row in rows:
                results.append(dict(zip(columns, row)))
            
            return json.dumps(results, indent=2, default=str)
        else:
            # For INSERT/UPDATE/DELETE, return row count
            conn.commit()
            return f"Query executed successfully. {cursor.rowcount} rows affected."
    
    except Exception as e:
        return f"Database error: {str(e)}"
    finally:
        if conn:
            conn.close()

# Setup example database
def setup_example_db():
    conn = sqlite3.connect("data.db")
    cursor = conn.cursor()
    
    # Create sample table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            department TEXT,
            salary REAL
        )
    ''')
    
    # Insert sample data
    cursor.execute("INSERT OR REPLACE INTO employees (id, name, department, salary) VALUES (1, 'Alice', 'Engineering', 75000)")
    cursor.execute("INSERT OR REPLACE INTO employees (id, name, department, salary) VALUES (2, 'Bob', 'Marketing', 65000)")
    
    conn.commit()
    conn.close()

# Setup and use
setup_example_db()
db_agent = Agent(name="DatabaseAgent", llm=llm, tools=[query_database])
```

## Specialized Tools

### Weather Tool

```python
@tool
def get_weather(city: str, api_key: str = "") -> str:
    """
    Get current weather information for a city.
    
    Args:
        city: Name of the city
        api_key: OpenWeatherMap API key (optional)
        
    Returns:
        Weather information as formatted string
    """
    if not api_key:
        # Mock weather data for demo
        import random
        
        weather_conditions = ["sunny", "cloudy", "rainy", "snowy", "foggy"]
        temp = random.randint(-10, 35)
        condition = random.choice(weather_conditions)
        humidity = random.randint(30, 90)
        
        return f"Weather in {city}: {condition}, {temp}°C, {humidity}% humidity"
    
    else:
        # Real API call
        try:
            url = f"http://api.openweathermap.org/data/2.5/weather"
            params = {
                "q": city,
                "appid": api_key,
                "units": "metric"
            }
            
            response = requests.get(url, params=params, timeout=10)
            data = response.json()
            
            if response.status_code == 200:
                weather = data["weather"][0]["description"]
                temp = data["main"]["temp"]
                humidity = data["main"]["humidity"]
                
                return f"Weather in {city}: {weather}, {temp}°C, {humidity}% humidity"
            else:
                return f"Error getting weather for {city}: {data.get('message', 'Unknown error')}"
        
        except Exception as e:
            return f"Weather API error: {str(e)}"

weather_agent = Agent(name="WeatherAgent", llm=llm, tools=[get_weather])
```

### Image Processing Tool

```python
@tool
def process_image(image_path: str, operation: str) -> str:
    """
    Process images with various operations.
    
    Args:
        image_path: Path to the image file
        operation: Type of processing (resize, rotate, filter, info)
        
    Returns:
        Result of the image processing operation
    """
    try:
        from PIL import Image
        import os
        
        if not os.path.exists(image_path):
            return f"Error: Image file {image_path} not found"
        
        image = Image.open(image_path)
        
        if operation == "info":
            return f"Image info: {image.size[0]}x{image.size[1]} pixels, {image.format} format, {image.mode} mode"
        
        elif operation == "resize":
            new_size = (800, 600)
            resized = image.resize(new_size)
            output_path = image_path.replace(".", "_resized.")
            resized.save(output_path)
            return f"Image resized to {new_size[0]}x{new_size[1]} and saved as {output_path}"
        
        elif operation == "rotate":
            rotated = image.rotate(90)
            output_path = image_path.replace(".", "_rotated.")
            rotated.save(output_path)
            return f"Image rotated 90 degrees and saved as {output_path}"
        
        elif operation == "grayscale":
            grayscale = image.convert("L")
            output_path = image_path.replace(".", "_grayscale.")
            grayscale.save(output_path)
            return f"Image converted to grayscale and saved as {output_path}"
        
        else:
            return f"Error: Unsupported operation '{operation}'. Use 'info', 'resize', 'rotate', or 'grayscale'"
    
    except ImportError:
        return "Error: PIL (Pillow) not installed. Run: pip install Pillow"
    except Exception as e:
        return f"Image processing error: {str(e)}"

image_agent = Agent(name="ImageProcessor", llm=llm, tools=[process_image])
```

## Tool Composition Patterns

### Workflow Tools

```python
@tool
def run_workflow(workflow_name: str, input_data: str) -> str:
    """
    Execute predefined workflows.
    
    Args:
        workflow_name: Name of the workflow to execute
        input_data: Input data for the workflow
        
    Returns:
        Workflow execution results
    """
    workflows = {
        "data_pipeline": lambda data: f"Processing {data} through ETL pipeline...",
        "report_generation": lambda data: f"Generating report from {data}...",
        "backup_process": lambda data: f"Backing up {data} to secure location..."
    }
    
    if workflow_name not in workflows:
        available = ", ".join(workflows.keys())
        return f"Error: Unknown workflow '{workflow_name}'. Available: {available}"
    
    try:
        result = workflows[workflow_name](input_data)
        return f"Workflow '{workflow_name}' completed: {result}"
    except Exception as e:
        return f"Workflow '{workflow_name}' failed: {str(e)}"

@tool
def schedule_task(task_description: str, schedule_time: str) -> str:
    """
    Schedule a task for later execution.
    
    Args:
        task_description: Description of the task to schedule
        schedule_time: When to execute the task (e.g., "in 5 minutes", "tomorrow at 9am")
        
    Returns:
        Confirmation of scheduled task
    """
    import datetime
    
    # Simple scheduling simulation
    current_time = datetime.datetime.now()
    task_id = f"task_{int(current_time.timestamp())}"
    
    return f"Task scheduled: '{task_description}' at {schedule_time} (ID: {task_id})"

workflow_agent = Agent(name="WorkflowManager", llm=llm, tools=[run_workflow, schedule_task])
```

### Multi-Step Tools

```python
@tool
def research_and_analyze(topic: str, depth: str = "medium") -> str:
    """
    Perform comprehensive research and analysis on a topic.
    
    Args:
        topic: Topic to research
        depth: Depth of analysis (light, medium, deep)
        
    Returns:
        Comprehensive research results
    """
    steps = []
    
    # Step 1: Web search
    steps.append(f"🔍 Searching for information about '{topic}'...")
    # Simulate search results
    search_results = f"Found 15 relevant articles about {topic}"
    steps.append(f"✅ Search completed: {search_results}")
    
    # Step 2: Analysis
    steps.append(f"📊 Analyzing information with {depth} depth...")
    if depth == "light":
        analysis = f"Basic overview of {topic} with key points"
    elif depth == "medium":
        analysis = f"Detailed analysis of {topic} with pros/cons and implications"
    else:  # deep
        analysis = f"Comprehensive analysis of {topic} with multiple perspectives and future predictions"
    
    steps.append(f"✅ Analysis completed: {analysis}")
    
    # Step 3: Summary
    steps.append(f"📝 Generating summary...")
    summary = f"Research summary for {topic}: {analysis}"
    steps.append(f"✅ Summary generated")
    
    return "\n".join(steps) + f"\n\n📋 Final Result:\n{summary}"

research_agent = Agent(name="Researcher", llm=llm, tools=[research_and_analyze])
```

## Tool Error Handling and Validation

### Input Validation Tool

```python
@tool
def validate_and_process(data: str, data_type: str, validation_rules: str = "") -> str:
    """
    Validate and process data according to specified rules.
    
    Args:
        data: Data to validate and process
        data_type: Type of data (email, phone, url, number, date)
        validation_rules: Additional validation rules (JSON string)
        
    Returns:
        Validation results and processed data
    """
    import re
    import json
    from datetime import datetime
    
    # Parse validation rules
    try:
        rules = json.loads(validation_rules) if validation_rules else {}
    except:
        rules = {}
    
    validation_results = []
    processed_data = data.strip()
    
    if data_type == "email":
        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if re.match(email_pattern, processed_data):
            validation_results.append("✅ Valid email format")
            processed_data = processed_data.lower()
        else:
            validation_results.append("❌ Invalid email format")
    
    elif data_type == "phone":
        # Remove non-digit characters
        digits_only = re.sub(r'[^\d]', '', processed_data)
        if len(digits_only) >= 10:
            validation_results.append("✅ Valid phone number")
            processed_data = f"+{digits_only}"
        else:
            validation_results.append("❌ Phone number too short")
    
    elif data_type == "url":
        url_pattern = r'^https?://.+'
        if re.match(url_pattern, processed_data):
            validation_results.append("✅ Valid URL format")
        else:
            validation_results.append("❌ Invalid URL format")
    
    elif data_type == "number":
        try:
            num = float(processed_data)
            validation_results.append("✅ Valid number")
            
            # Check additional rules
            if "min" in rules and num < rules["min"]:
                validation_results.append(f"❌ Number below minimum ({rules['min']})")
            if "max" in rules and num > rules["max"]:
                validation_results.append(f"❌ Number above maximum ({rules['max']})")
            
            processed_data = str(num)
        except ValueError:
            validation_results.append("❌ Not a valid number")
    
    elif data_type == "date":
        date_formats = ['%Y-%m-%d', '%m/%d/%Y', '%d.%m.%Y']
        parsed_date = None
        
        for fmt in date_formats:
            try:
                parsed_date = datetime.strptime(processed_data, fmt)
                break
            except ValueError:
                continue
        
        if parsed_date:
            validation_results.append("✅ Valid date format")
            processed_data = parsed_date.strftime('%Y-%m-%d')
        else:
            validation_results.append("❌ Invalid date format")
    
    else:
        validation_results.append(f"❌ Unknown data type: {data_type}")
    
    result = {
        "original_data": data,
        "processed_data": processed_data,
        "validation_results": validation_results,
        "is_valid": all("✅" in result for result in validation_results)
    }
    
    return json.dumps(result, indent=2)

validation_agent = Agent(name="DataValidator", llm=llm, tools=[validate_and_process])
```

### Safe Execution Tool

```python
@tool
def safe_execute(code: str, language: str = "python") -> str:
    """
    Safely execute code in a controlled environment.
    
    Args:
        code: Code to execute
        language: Programming language (python, javascript)
        
    Returns:
        Execution results or error message
    """
    import subprocess
    import tempfile
    import os
    
    # Security checks
    dangerous_keywords = ["import os", "subprocess", "exec", "eval", "__import__"]
    if any(keyword in code for keyword in dangerous_keywords):
        return "❌ Error: Code contains potentially dangerous operations"
    
    try:
        if language == "python":
            # Create temporary file
            with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
                f.write(code)
                temp_file = f.name
            
            # Execute with timeout
            result = subprocess.run(
                ['python', temp_file],
                capture_output=True,
                text=True,
                timeout=10  # 10 second timeout
            )
            
            # Clean up
            os.unlink(temp_file)
            
            if result.returncode == 0:
                return f"✅ Execution successful:\n{result.stdout}"
            else:
                return f"❌ Execution failed:\n{result.stderr}"
        
        elif language == "javascript":
            # Use Node.js if available
            with tempfile.NamedTemporaryFile(mode='w', suffix='.js', delete=False) as f:
                f.write(code)
                temp_file = f.name
            
            result = subprocess.run(
                ['node', temp_file],
                capture_output=True,
                text=True,
                timeout=10
            )
            
            os.unlink(temp_file)
            
            if result.returncode == 0:
                return f"✅ Execution successful:\n{result.stdout}"
            else:
                return f"❌ Execution failed:\n{result.stderr}"
        
        else:
            return f"❌ Unsupported language: {language}"
    
    except subprocess.TimeoutExpired:
        return "❌ Code execution timed out (10 seconds)"
    except FileNotFoundError:
        return f"❌ {language} interpreter not found"
    except Exception as e:
        return f"❌ Execution error: {str(e)}"

code_agent = Agent(name="CodeExecutor", llm=llm, tools=[safe_execute])
```

## Tool Performance and Monitoring

### Performance Monitoring Tool

```python
import time
import functools

def monitor_tool_performance(func):
    """Decorator to monitor tool performance."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        
        try:
            result = func(*args, **kwargs)
            success = True
            error = None
        except Exception as e:
            result = f"Tool error: {str(e)}"
            success = False
            error = str(e)
        
        end_time = time.time()
        duration = end_time - start_time
        
        # Log performance metrics
        performance_log = {
            "tool_name": func.__name__,
            "duration": round(duration, 3),
            "success": success,
            "timestamp": time.time()
        }
        
        if error:
            performance_log["error"] = error
        
        print(f"🔧 Tool: {func.__name__} | Duration: {duration:.3f}s | Success: {success}")
        
        return result
    
    return wrapper

# Apply to tools
@tool
@monitor_tool_performance
def monitored_calculation(expression: str) -> str:
    """Monitored calculation tool."""
    time.sleep(0.1)  # Simulate processing time
    try:
        result = eval(expression)
        return f"Result: {result}"
    except Exception as e:
        return f"Error: {str(e)}"

# Usage
monitored_agent = Agent(name="MonitoredAgent", llm=llm, tools=[monitored_calculation])
```

### Tool Usage Analytics

```python
class ToolAnalytics:
    def __init__(self):
        self.usage_stats = {}
    
    def record_usage(self, tool_name, duration, success):
        if tool_name not in self.usage_stats:
            self.usage_stats[tool_name] = {
                "total_calls": 0,
                "successful_calls": 0,
                "total_duration": 0,
                "average_duration": 0,
                "success_rate": 0
            }
        
        stats = self.usage_stats[tool_name]
        stats["total_calls"] += 1
        stats["total_duration"] += duration
        stats["average_duration"] = stats["total_duration"] / stats["total_calls"]
        
        if success:
            stats["successful_calls"] += 1
        
        stats["success_rate"] = (stats["successful_calls"] / stats["total_calls"]) * 100
    
    def get_report(self):
        report = "📊 Tool Usage Analytics:\n\n"
        
        for tool_name, stats in self.usage_stats.items():
            report += f"🔧 {tool_name}:\n"
            report += f"   Total calls: {stats['total_calls']}\n"
            report += f"   Success rate: {stats['success_rate']:.1f}%\n"
            report += f"   Average duration: {stats['average_duration']:.3f}s\n"
            report += f"   Total duration: {stats['total_duration']:.3f}s\n\n"
        
        return report

# Global analytics instance
analytics = ToolAnalytics()

@tool
def analytics_wrapper(original_tool):
    """Wrapper to add analytics to any tool."""
    def wrapper(*args, **kwargs):
        start_time = time.time()
        
        try:
            result = original_tool(*args, **kwargs)
            success = True
        except Exception as e:
            result = f"Error: {str(e)}"
            success = False
        
        duration = time.time() - start_time
        analytics.record_usage(original_tool.__name__, duration, success)
        
        return result
    
    wrapper.__name__ = original_tool.__name__
    wrapper.__doc__ = original_tool.__doc__
    return wrapper

@tool
def get_analytics_report() -> str:
    """Get tool usage analytics report."""
    return analytics.get_report()

analytics_agent = Agent(name="AnalyticsAgent", llm=llm, tools=[get_analytics_report])
```

## Best Practices

### Tool Design Guidelines

```python
# ✅ Good: Clear, specific tool function
@tool
def format_phone_number(phone: str, country_code: str = "US") -> str:
    """
    Format phone number according to country standards.
    
    Args:
        phone: Raw phone number
        country_code: Country code for formatting (US, UK, etc.)
        
    Returns:
        Formatted phone number
    """
    # Implementation
    pass

# ❌ Bad: Vague, overly broad tool function
@tool
def do_stuff(input_data: str) -> str:
    """Do various operations on data."""
    # Unclear what this does
    pass
```

### Error Handling Best Practices

```python
# ✅ Good: Comprehensive error handling
@tool
def robust_file_reader(file_path: str) -> str:
    """Read file with proper error handling."""
    import os
    
    try:
        # Validate input
        if not file_path:
            return "Error: No file path provided"
        
        if not os.path.exists(file_path):
            return f"Error: File '{file_path}' not found"
        
        if not os.access(file_path, os.R_OK):
            return f"Error: No read permission for '{file_path}'"
        
        # Check file size (avoid reading huge files)
        file_size = os.path.getsize(file_path)
        if file_size > 10 * 1024 * 1024:  # 10MB limit
            return f"Error: File too large ({file_size} bytes). Maximum: 10MB"
        
        # Read file
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        return f"Successfully read {len(content)} characters from {file_path}"
    
    except UnicodeDecodeError:
        return f"Error: Cannot decode file '{file_path}' as UTF-8"
    except PermissionError:
        return f"Error: Permission denied accessing '{file_path}'"
    except Exception as e:
        return f"Unexpected error reading '{file_path}': {str(e)}"

# ❌ Bad: No error handling
@tool
def fragile_file_reader(file_path: str) -> str:
    """Read file without error handling."""
    with open(file_path, 'r') as f:  # Will crash on many errors
        return f.read()
```

### Documentation Best Practices

```python
# ✅ Good: Comprehensive docstring
@tool
def advanced_calculator(expression: str, precision: int = 2) -> str:
    """
    Perform mathematical calculations with specified precision.
    
    This tool can handle basic arithmetic operations, mathematical functions,
    and supports decimal precision control.
    
    Args:
        expression (str): Mathematical expression to evaluate.
                         Supports +, -, *, /, ** (power), and functions like
                         sin(), cos(), log(), sqrt(), abs()
        precision (int, optional): Number of decimal places in result.
                                  Defaults to 2. Range: 0-10.
    
    Returns:
        str: Calculation result formatted to specified precision,
             or error message if calculation fails.
    
    Examples:
        - "2 + 2" → "Result: 4.00"
        - "sin(3.14159/2)" → "Result: 1.00"
        - "sqrt(16)" → "Result: 4.00"
    
    Note:
        Uses Python's eval() with restricted namespace for safety.
        Complex numbers and advanced functions require import.
    """
    # Implementation
    pass

# ❌ Bad: Minimal documentation
@tool
def calc(expr: str) -> str:
    """Do math."""
    # Users won't know what this supports
    pass
```

### Tool Organization

```python
# ✅ Good: Organize tools by domain
class MathTools:
    @staticmethod
    @tool
    def basic_calculator(expression: str) -> str:
        """Basic arithmetic calculator."""
        pass
    
    @staticmethod
    @tool
    def statistical_analysis(data: str) -> str:
        """Perform statistical analysis on data."""
        pass

class FileTools:
    @staticmethod
    @tool
    def read_file(path: str) -> str:
        """Read file contents."""
        pass
    
    @staticmethod
    @tool
    def write_file(path: str, content: str) -> str:
        """Write content to file."""
        pass

# Create agent with organized tools
math_agent = Agent(
    name="MathAgent",
    llm=llm,
    tools=[MathTools.basic_calculator, MathTools.statistical_analysis]
)

file_agent = Agent(
    name="FileAgent", 
    llm=llm,
    tools=[FileTools.read_file, FileTools.write_file]
)

# ✅ Good: Multi-domain agent
swiss_army_agent = Agent(
    name="SwissArmyAgent",
    llm=llm,
    tools=[
        MathTools.basic_calculator,
        FileTools.read_file,
        get_weather,
        send_email
    ]
)
```

This comprehensive guide covers the complete tools system in Kryon. Use these patterns and best practices to create powerful, reliable tools that extend your agents' capabilities effectively.