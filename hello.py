from fastmcp import FastMCP
import random 
import json 


mcp=FastMCP("Simple Calculator Server")

@mcp.tool()
def add_numbers(a:int,b:int)->int:
    """Add two numbers
    args
    a:first_number
    b:second_number
    Return 
    Sum of a and b 
    """
    return a+b

@mcp.tool()
def generate_number(min_range:int=1,max_range:int=100)->int:
    """_summary_

    Args:
        min_range (int, optional): _description_. Defaults to 1.
        max_range (int, optional): _description_. Defaults to 100.

    Returns:
        int: _description_
    """
    return random.randint(min_range,max_range)

@mcp.resource("info://server")

def server_info()->str:
    """Get Information About the Server"""
    
    info={
        "name":"Simple Calculator Server",
        "Version":"1.0.0",
        "Description":"A basic MCP server with math tools",
        "tools":["add_numbers","generate_number"],
        "author":"Your Name"
    }
    return json.dumps(info,indent=2)
if __name__=="__main__":
    mcp.run(transport="http",host="0.0.0.0",port=8000)