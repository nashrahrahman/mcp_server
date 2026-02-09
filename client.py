from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent # use by create an agent and then we will be able to utiise the toos
# from langchain.agents import create_agent

from langchain_groq import ChatGroq
# from langchain_core import 
from dotenv import load_dotenv
load_dotenv()

import asyncio 

async def main():
    client=MultiServerMCPClient(

        {
            "math":{
                "command":"python",
                "args":["math_server.py"], # abs path
                "transport":"stdio"
            },
            "weather":{
                "url": "http://localhost:8000/mcp",
                "transport":"streamable_http"
            }
        }
    )
    import os 
    os.environ["GROQ_API_KEY"]=os.getenv("GROQ_API_KEY")

    tools=await client.get_tools()
    # model=ChatGroq(model="qwen-qwq-32b")
    model=ChatGroq(model="llama-3.1-8b-instant")
    agent=create_react_agent(
        model,tools
    )
    math_response = await agent.ainvoke(
        {"messages": [{"role":"user", "content":"what's 3 + 5 ?"}]}  # "what's (3 + 5) x 12 ?"
    )
    print("math response: ", math_response['messages'][-1].content)

    weather_response = await agent.ainvoke(
        {"messages": [{"role":"user", "content":"what's the weather in Australia?"}]}
    )
    print("weather response: ", weather_response['messages'][-1].content)


asyncio.run(main())