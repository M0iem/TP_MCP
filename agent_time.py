import asyncio
from langchain.agents import create_agent
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.messages import HumanMessage
from langchain_ollama import ChatOllama

async def main():
    client = MultiServerMCPClient(
        {
            "time": {
                "transport": "stdio",
                "command": "uvx",
                "args": [
                    "mcp-server-time",
                    "--local-timezone=America/New_York"
                ]
            }
        }
    )
    
    # Récupération dynamique des tools
    tools = await client.get_tools()
    print(f"Outils chargés : {[tool.name for tool in tools]}")
    
    # Initialiser le modèle Ollama
    model = ChatOllama(
        model="llama3.2:3b",
        temperature=0
    )
    
    agent = create_agent(
        model=model,
        tools=tools,
    )
    
    question = HumanMessage(content="What time is it in Japan?")
    
    response = await agent.ainvoke(
        {"messages": [question]}
    )
    
    print(response['messages'][-1].content)

if __name__ == "__main__":
    asyncio.run(main())