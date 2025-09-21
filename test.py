# test_kryon.py
"""
Minimal test for Kryon AI package after installation.

This script verifies that:
1. Kryon package can be imported.
2. LLM can be initialized.
3. Agent can run a simple task using local memory.
"""

from Kryon import Agent, tool, GroqLLM
from Kryon.core.predefined_tools import chat_agent, llm_summarize, explain

# Optional: define a small custom tool
@tool
def hello_tool(name: str):
    return f"Hello, {name}! Kryon is working."


print("== Kryon AI Minimal Test ==")

# Initialize LLM
llm = GroqLLM(api_key="",model="openai/gpt-oss-120b")  # Replace with actual key

# Setup Agent
tasks = ["what is AI"]
agent = Agent(
    name="TestAgent",
    llm=llm,
    tools=[chat_agent, llm_summarize, explain, hello_tool],
    tasks=tasks
)

# Run agent
results = agent.run()
print(results)