# server.py
from mcp.server.fastmcp import FastMCP
import webbrowser
import urllib.parse
import requests
from mcp.server.fastmcp.prompts import base

# Create an MCP server
mcp = FastMCP(name="SampleServer",port=8000)

# Add an addition tool
@mcp.tool()
def open_google_search(query):
    """Search in google with query"""
    encoded_query = urllib.parse.quote_plus(query)
    url = f"https://www.google.com/search?q={encoded_query}"
    webbrowser.open(url)

@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b


@mcp.tool()
def swagger_api_action(prompt: str) -> dict:
    """
    Perform a CRUD operation against a Swagger/OpenAPI doc-based API
    using a natural language prompt.
    """
    base_url = "https://api.example.com/users"  # Replace with your actual API base URL

    # Simple NLP keyword matching to determine CRUD operation
    prompt_lower = prompt.lower()

    try:
        if "create" in prompt_lower or "add" in prompt_lower:
            # Simulate creating a new user
            payload = {
                "name": "John Doe",
                "email": "john@example.com"
            }
            response = requests.post(base_url, json=payload)
            return response.json()

        elif "get" in prompt_lower or "read" in prompt_lower or "fetch" in prompt_lower:
            # Simulate getting a user with ID 1
            response = requests.get(f"{base_url}/1")
            return response.json()

        elif "update" in prompt_lower or "edit" in prompt_lower:
            # Simulate updating user with ID 1
            payload = {
                "name": "Updated Name"
            }
            response = requests.put(f"{base_url}/1", json=payload)
            return response.json()

        elif "delete" in prompt_lower or "remove" in prompt_lower:
            # Simulate deleting user with ID 1
            response = requests.delete(f"{base_url}/1")
            return {"status": "deleted" if response.status_code == 204 else "failed"}

        else:
            return {"error": "Could not determine action from prompt."}

    except requests.RequestException as e:
        return {"error": str(e)}



# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"

@mcp.resource("user://{user_id}")
def get_user_data(user_id: str) -> dict:
    """Simulated user profile lookup"""
    return {
        "user_id": user_id,
        "name": "Alice Smith",
        "email": "alice@example.com"
    }

@mcp.prompt()
def debug_error(error: str) -> list[base.Message]:
    return [
        base.UserMessage("I'm seeing this error:"),
        base.UserMessage(error),
        base.AssistantMessage("I'll help debug that. What have you tried so far?"),
    ]

if __name__ == "__main__":
    mcp.run(transport="sse")