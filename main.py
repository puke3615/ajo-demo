"""
Demonstration of MCP Client Wrapper usage
"""
import asyncio
from mcp_client_wrapper import MCPClientWrapper, list_tools_sync, call_tool_sync


async def async_demo():
    """Demonstrate async usage of MCPClientWrapper"""
    print("=== Async Demo ===\n")
    
    wrapper = MCPClientWrapper()
    
    # List all available tools
    print("Fetching available tools...")
    tools = await wrapper.list_tools()
    print(f"Found {len(tools)} tools:\n")
    
    for i, tool in enumerate(tools, 1):
        name = tool.get('name', 'Unknown')
        description = tool.get('description', 'No description')
        print(f"{i}. {name}")
        print(f"   Description: {description}\n")
    
    # If tools are available, demonstrate calling one
    if tools:
        first_tool = tools[0]
        tool_name = first_tool.get('name')
        print(f"Calling tool: {tool_name}")
        
        # Get input schema if available
        input_schema = first_tool.get('inputSchema', {})
        print(f"Input schema: {input_schema}\n")
        
        # Call with empty parameters (adjust based on actual tool requirements)
        try:
            result = await wrapper.call_tool(tool_name, {})
            print(f"Result: {result}\n")
        except Exception as e:
            print(f"Error calling tool: {e}\n")


def sync_demo():
    """Demonstrate synchronous usage with wrapper functions"""
    print("\n=== Sync Demo ===\n")
    
    try:
        # List tools using sync wrapper
        print("Fetching available tools (sync)...")
        tools = list_tools_sync()
        print(f"Found {len(tools)} tools\n")
        
        # Call a tool using sync wrapper
        if tools:
            tool_name = tools[0].get('name')
            print(f"Calling tool: {tool_name} (sync)")
            result = call_tool_sync(tool_name, {})
            print(f"Result: {result}\n")
            
    except Exception as e:
        print(f"Error: {e}\n")


def main():
    """Main entry point"""
    print("MCP Client Wrapper Demo\n")
    print("=" * 50)
    
    try:
        # Run async demo
        asyncio.run(async_demo())
        
        # Run sync demo
        sync_demo()
        
        print("=" * 50)
        print("Demo completed successfully!")
        
    except Exception as e:
        print(f"\nError: {e}")
        print("\nPlease ensure the MCP server is running at:")
        print("http://localhost:9004/pixelle/mcp")


if __name__ == "__main__":
    main()
