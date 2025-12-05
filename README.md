# MCP Client Wrapper

A Python wrapper for interacting with MCP (Model Context Protocol) servers using the streamable-http protocol, built on top of [fastmcp](https://gofastmcp.com/).

## Features

- 🔌 Easy connection to MCP servers via streamable-http
- 🛠️ Two main methods: `list_tools()` and `call_tool()`
- ⚡ Both async and sync interfaces
- 📦 Type hints and comprehensive documentation
- ✅ Production-ready error handling

## Installation

This project uses [uv](https://github.com/astral-sh/uv) for dependency management. If you don't have uv installed:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Then install dependencies:

```bash
uv sync
```

## Quick Start

### Async Usage

```python
import asyncio
from mcp_client_wrapper import MCPClientWrapper

async def main():
    # Initialize the wrapper
    wrapper = MCPClientWrapper("http://localhost:9004/pixelle/mcp")
    
    # List all available tools
    tools = await wrapper.list_tools()
    print(f"Found {len(tools)} tools")
    for tool in tools:
        print(f"- {tool['name']}: {tool['description']}")
    
    # Call a specific tool
    result = await wrapper.call_tool("tool_name", {"param": "value"})
    print(result.content)

asyncio.run(main())
```

### Sync Usage

```python
from mcp_client_wrapper import list_tools_sync, call_tool_sync

# List tools
tools = list_tools_sync("http://localhost:9004/pixelle/mcp")

# Call a tool
result = call_tool_sync("tool_name", {"param": "value"})
print(result.content)
```

## API Reference

### `MCPClientWrapper`

Main wrapper class for MCP server interaction.

#### `__init__(server_url: str)`

Initialize the wrapper with a server URL.

**Parameters:**
- `server_url` (str): The URL of the MCP server (default: `http://localhost:9004/pixelle/mcp`)

#### `async list_tools() -> list[dict]`

Query and return all available MCP tools from the server.

**Returns:**
- `list[dict]`: A list of tool metadata dictionaries with fields:
  - `name`: Tool name
  - `description`: Tool description
  - `inputSchema`: JSON schema for input parameters
  - Other metadata fields

**Example:**
```python
tools = await wrapper.list_tools()
for tool in tools:
    print(tool['name'], tool['description'])
```

#### `async call_tool(tool_name: str, payload: dict = None) -> CallToolResult`

Execute a specific MCP tool with optional parameters.

**Parameters:**
- `tool_name` (str): The name of the tool to execute
- `payload` (dict, optional): Dictionary of parameters to pass to the tool

**Returns:**
- `CallToolResult`: Object containing:
  - `content`: List of content items (text, images, etc.)
  - `structured_content`: Structured data (if available)
  - `data`: Raw data dictionary
  - `is_error`: Boolean indicating if execution failed

**Example:**
```python
result = await wrapper.call_tool("greet", {"name": "Alice"})
print(result.content[0].text)  # Access text content
```

### Synchronous Wrappers

#### `list_tools_sync(server_url: str) -> list[dict]`

Synchronous version of `list_tools()`.

#### `call_tool_sync(tool_name: str, payload: dict = None, server_url: str) -> CallToolResult`

Synchronous version of `call_tool()`.

## Running Examples

### Run the demo

```bash
uv run python main.py
```

### Run tests

```bash
uv run python test_mcp_wrapper.py
```

The test suite will:
1. Test server connection
2. Verify `list_tools()` functionality
3. Test `call_tool()` execution

### Quick test

```bash
uv run python mcp_client_wrapper.py
```

## Project Structure

```
ajo-demo/
├── mcp_client_wrapper.py   # Main wrapper module
├── main.py                  # Demo usage examples
├── test_mcp_wrapper.py      # Comprehensive test suite
├── debug_tools.py           # Debug utilities
├── pyproject.toml           # Project dependencies
└── README.md                # This file
```

## Requirements

- Python >= 3.11
- fastmcp library
- A running MCP server (streamable-http protocol)

## Error Handling

The wrapper includes comprehensive error handling:

```python
try:
    tools = await wrapper.list_tools()
except Exception as e:
    print(f"Error: {e}")
    # Handle connection errors, server errors, etc.
```

## Contributing

Feel free to submit issues or pull requests!

## License

MIT

## Acknowledgments

Built with [fastmcp](https://gofastmcp.com/) - A fast and elegant MCP framework for Python.
