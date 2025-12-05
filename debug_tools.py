"""Quick debug script to check what list_tools actually returns"""
import asyncio
from mcp_client_wrapper import MCPClientWrapper

async def debug():
    wrapper = MCPClientWrapper()
    tools = await wrapper.list_tools()
    
    print(f"Type of tools: {type(tools)}")
    print(f"Length: {len(tools)}")
    
    if tools:
        print(f"\nType of first tool: {type(tools[0])}")
        print(f"First tool content: {tools[0]}")
        print(f"\nFirst tool dir: {dir(tools[0])}")
        
        # Try to access as object
        if hasattr(tools[0], '__dict__'):
            print(f"\nFirst tool __dict__: {tools[0].__dict__}")
        
        # Try to get name
        if hasattr(tools[0], 'name'):
            print(f"\nFirst tool name (attr): {tools[0].name}")

asyncio.run(debug())
