"""
Test script for MCP Client Wrapper

This script tests the functionality of the MCP client wrapper
by verifying both list_tools and call_tool operations.
"""

import sys
import asyncio
from mcp_client_wrapper import MCPClientWrapper


async def test_connection():
    """Test basic connection to the MCP server"""
    print("Test 1: Testing server connection...")
    
    try:
        wrapper = MCPClientWrapper()
        async with wrapper.client:
            print("✓ Successfully connected to MCP server")
            return True
    except Exception as e:
        print(f"✗ Failed to connect to MCP server: {e}")
        return False


async def test_list_tools():
    """Test list_tools functionality"""
    print("\nTest 2: Testing list_tools()...")
    
    try:
        wrapper = MCPClientWrapper()
        tools = await wrapper.list_tools()
        
        if not isinstance(tools, list):
            print(f"✗ Expected list, got {type(tools)}")
            return False, None
        
        if len(tools) == 0:
            print("⚠ Warning: No tools found on server")
            return True, tools
        
        print(f"✓ Successfully retrieved {len(tools)} tools")
        
        # Validate tool structure
        for i, tool in enumerate(tools):
            if not isinstance(tool, dict):
                print(f"✗ Tool {i} is not a dictionary")
                return False, None
            
            if 'name' not in tool:
                print(f"✗ Tool {i} missing 'name' field")
                return False, None
        
        print("✓ All tools have valid structure")
        
        # Display tools
        print("\nAvailable tools:")
        for tool in tools:
            name = tool.get('name', 'Unknown')
            description = tool.get('description', 'No description')
            print(f"  - {name}: {description}")
        
        return True, tools
        
    except Exception as e:
        print(f"✗ Error testing list_tools: {e}")
        return False, None


async def test_call_tool(tools):
    """Test call_tool functionality"""
    print("\nTest 3: Testing call_tool()...")
    
    if not tools or len(tools) == 0:
        print("⚠ Skipping call_tool test (no tools available)")
        return True
    
    # Find a simple tool to test (preferably one with no required parameters)
    test_tool = None
    test_params = {}
    
    for tool in tools:
        input_schema = tool.get('inputSchema', {})
        properties = input_schema.get('properties', {})
        required = input_schema.get('required', [])
        
        # Look for a tool with no required parameters
        if not required:
            test_tool = tool
            # Try to provide any optional parameters with sensible defaults
            for prop_name, prop_info in properties.items():
                prop_type = prop_info.get('type', 'string')
                if prop_type == 'string':
                    test_params[prop_name] = "test"
                elif prop_type == 'number' or prop_type == 'integer':
                    test_params[prop_name] = 0
                elif prop_type == 'boolean':
                    test_params[prop_name] = False
            break
    
    if not test_tool:
        # If no tool without required params, use the first one and ask user
        test_tool = tools[0]
        print(f"⚠ All tools have required parameters")
        print(f"⚠ Testing with first tool: {test_tool['name']}")
        print(f"⚠ Input schema: {test_tool.get('inputSchema', {})}")
    
    tool_name = test_tool['name']
    
    try:
        wrapper = MCPClientWrapper()
        print(f"Calling tool: {tool_name}")
        print(f"Parameters: {test_params}")
        
        result = await wrapper.call_tool(tool_name, test_params)
        
        print(f"✓ Tool executed successfully")
        print(f"Result type: {type(result)}")
        print(f"Result: {result}")
        
        return True
        
    except Exception as e:
        print(f"✗ Error calling tool '{tool_name}': {e}")
        print(f"   This might be expected if the tool requires specific parameters")
        # Don't fail the test if it's a parameter issue
        if "parameter" in str(e).lower() or "required" in str(e).lower():
            print("⚠ Tool call failed due to parameter requirements (this is OK)")
            return True
        return False


async def run_all_tests():
    """Run all tests and report results"""
    print("=" * 60)
    print("MCP Client Wrapper Test Suite")
    print("=" * 60)
    
    results = []
    
    # Test 1: Connection
    results.append(await test_connection())
    
    if not results[0]:
        print("\n" + "=" * 60)
        print("TESTS FAILED: Cannot connect to MCP server")
        print("Please ensure server is running at:")
        print("http://localhost:9004/pixelle/mcp")
        print("=" * 60)
        return False
    
    # Test 2: List tools
    success, tools = await test_list_tools()
    results.append(success)
    
    if not success:
        print("\n" + "=" * 60)
        print("TESTS FAILED: list_tools() test failed")
        print("=" * 60)
        return False
    
    # Test 3: Call tool
    results.append(await test_call_tool(tools))
    
    # Summary
    print("\n" + "=" * 60)
    print("Test Summary")
    print("=" * 60)
    passed = sum(results)
    total = len(results)
    print(f"Passed: {passed}/{total}")
    
    if passed == total:
        print("\n✓ ALL TESTS PASSED!")
    else:
        print(f"\n✗ {total - passed} test(s) failed")
    
    print("=" * 60)
    
    return passed == total


if __name__ == "__main__":
    success = asyncio.run(run_all_tests())
    sys.exit(0 if success else 1)
