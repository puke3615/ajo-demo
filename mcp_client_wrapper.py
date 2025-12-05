"""
MCP Client Wrapper for Streamable-HTTP Protocol

This module provides a wrapper around fastmcp's Client to interact with
MCP servers using the streamable-http protocol.
"""

import asyncio
from typing import Optional
from fastmcp import Client
from fastmcp.client.client import CallToolResult


class MCPClientWrapper:
    """
    Wrapper class for interacting with an MCP server via streamable-http protocol.
    
    Attributes:
        server_url (str): The URL of the MCP server
        client (Client): The fastmcp Client instance
    """
    
    def __init__(self, server_url: str = "http://localhost:9004/pixelle/mcp"):
        """
        Initialize the MCP client wrapper.
        
        Args:
            server_url (str): The URL of the MCP server. 
                            Defaults to "http://localhost:9004/pixelle/mcp"
        """
        self.server_url = server_url
        self.client = Client(server_url)
    
    async def list_tools(self) -> list[dict]:
        """
        Query and return all available MCP tools from the server.
        
        Returns:
            list[dict]: A list of tool metadata dictionaries. Each dictionary contains
                       information about a tool including its name, description, and parameters.
        
        Raises:
            Exception: If there's an error connecting to the server or fetching tools
        
        Example:
            >>> wrapper = MCPClientWrapper()
            >>> tools = await wrapper.list_tools()
            >>> print(tools)
            [{'name': 'greet', 'description': 'Greet someone', ...}]
        """
        try:
            async with self.client:
                tools = await self.client.list_tools()
                # Convert Tool objects to dictionaries
                return [tool.model_dump() if hasattr(tool, 'model_dump') else dict(tool) for tool in tools]
        except Exception as e:
            raise Exception(f"Failed to list tools from {self.server_url}: {str(e)}") from e
    
    async def call_tool(self, tool_name: str, payload: Optional[dict] = None) -> CallToolResult:
        """
        Execute a specific MCP tool with optional parameters.
        
        Args:
            tool_name (str): The name of the tool to execute
            payload (dict, optional): Dictionary of parameters to pass to the tool. 
                                     Defaults to None (empty dict).
        
        Returns:
            CallToolResult: The result object from the tool execution.
                           Contains content, structured_content, data, and is_error fields.
        
        Raises:
            Exception: If there's an error executing the tool or connecting to the server
        
        Example:
            >>> wrapper = MCPClientWrapper()
            >>> result = await wrapper.call_tool("greet", {"name": "Alice"})
            >>> print(result.content)
            [TextContent(type='text', text='Hello, Alice!')]
        """
        if payload is None:
            payload = {}
        
        try:
            async with self.client:
                result = await self.client.call_tool(tool_name, payload)
                return result
        except Exception as e:
            raise Exception(
                f"Failed to call tool '{tool_name}' on {self.server_url}: {str(e)}"
            ) from e


# Synchronous wrapper functions for easier usage
def list_tools_sync(server_url: str = "http://localhost:9004/pixelle/mcp") -> list[dict]:
    """
    Synchronous wrapper for list_tools().
    
    Args:
        server_url (str): The URL of the MCP server
    
    Returns:
        list[dict]: A list of tool metadata dictionaries
    
    Example:
        >>> tools = list_tools_sync()
        >>> for tool in tools:
        ...     print(tool['name'])
    """
    wrapper = MCPClientWrapper(server_url)
    return asyncio.run(wrapper.list_tools())


def call_tool_sync(
    tool_name: str, 
    payload: Optional[dict] = None,
    server_url: str = "http://localhost:9004/pixelle/mcp"
) -> CallToolResult:
    """
    Synchronous wrapper for call_tool().
    
    Args:
        tool_name (str): The name of the tool to execute
        payload (dict, optional): Dictionary of parameters to pass to the tool
        server_url (str): The URL of the MCP server
    
    Returns:
        CallToolResult: The result object from the tool execution
    
    Example:
        >>> result = call_tool_sync("greet", {"name": "Bob"})
        >>> print(result.content)
    """
    wrapper = MCPClientWrapper(server_url)
    return asyncio.run(wrapper.call_tool(tool_name, payload))


if __name__ == "__main__":
    # Quick test when run directly
    print("Testing MCP Client Wrapper...")
    print(f"\nAttempting to connect to default server...")
    
    try:
        # Test list_tools
        print("\n--- Testing list_tools() ---")
        tools = list_tools_sync()
        print(f"Found {len(tools)} tools:")
        for tool in tools:
            print(f"  - {tool.get('name', 'Unknown')}: {tool.get('description', 'No description')}")
        
        # Test call_tool if tools are available
        if tools:
            first_tool = tools[0]
            tool_name = first_tool.get('name')
            print(f"\n--- Testing call_tool() with '{tool_name}' ---")
            
            # Try to call the first tool with empty parameters
            result = call_tool_sync(tool_name, {})
            print(f"Result: {result}")
        
        print("\n✓ All tests passed!")
        
    except Exception as e:
        print(f"\n✗ Error: {e}")
        print("\nPlease ensure the MCP server is running at http://localhost:9004/pixelle/mcp")
