# a thrid party call 
# how things work in server 

from mcp.server.fastmcp import FastMCP

mcp=FastMCP("Weather")

@mcp.tool()
async def get_weather(location:str)->str:
    """ 
    Get the weather of a location 
    """
    return "it's raining in Australia"

if __name__=="__main__":
    mcp.run(transport="streamable-http")

