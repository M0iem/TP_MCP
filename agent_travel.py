import asyncio
from langchain.agents import create_agent
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.messages import HumanMessage
from langchain_ollama import ChatOllama

async def main():
    print("Connexion au serveur MCP distant (Kiwi.com)...")
    
    client = MultiServerMCPClient(
        {
            "travel_server": {
                "transport": "streamable_http",
                "url": "https://mcp.kiwi.com"
            }
        }
    )
    
    # Récupération des outils
    print("Chargement des outils distants...")
    tools = await client.get_tools()
    print(f"✓ Outils disponibles : {[tool.name for tool in tools]}")
    
    # Initialiser Ollama (au lieu de GPT)
    print("Initialisation du modèle Ollama...")
    model = ChatOllama(
        model="llama3.2:3b",
        temperature=0
    )
    
    # Créer l'agent
    agent = create_agent(
        model=model,
        tools=tools,
        system_prompt="You are a travel agent. No follow up questions."
    )
    config = {"configurable": {"thread_id": "1"}}
    
    # Poser la question
    question = HumanMessage(content="Get me a direct flight from Rabat to Agadir on August 31st")
    print(f"\nQuestion: {question.content}")
    print("\nRéponse de l'agent:")
    print("-" * 50)
    
    response = await agent.ainvoke(
        {"messages": [question]},
        config=config
    )
    
    print(response['messages'][-1].content)
    print("-" * 50)

if __name__ == "__main__":
    asyncio.run(main())