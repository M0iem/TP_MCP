import asyncio
from langchain.agents import create_agent
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.messages import HumanMessage
from langchain_ollama import ChatOllama

async def main():
    client = MultiServerMCPClient(
        {
            "local_server": {
                "transport": "stdio",
                "command": "python",
                "args": ["mcp_local_server.py"],
            }
        }
    )
    
    # Récupération UNIQUEMENT de la ressource (pas les tools)
    resources = await client.get_resources("local_server")
    
    # Récupération du prompt
    prompt_result = await client.get_prompt("local_server", "prompt")
    prompt = prompt_result[0].text if prompt_result else ""
    
    # Initialiser le modèle
    model = ChatOllama(
        model="llama3.2:3b",
        temperature=0
    )
    
    # Créer l'agent SANS outils (juste la ressource)
    agent = create_agent(
        model=model,
        tools=[],  # Pas d'outils pour éviter l'erreur
        system_prompt=prompt
    )
    config = {"configurable": {"thread_id": "1"}}
    
    response = await agent.ainvoke(
        {"messages": [HumanMessage(content="What information can you access about langchain-mcp-adapters?")]},
        config=config
    )
    print(response)

if __name__ == "__main__":
    asyncio.run(main())