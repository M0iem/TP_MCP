![Status](https://img.shields.io/badge/status-completed-brightgreen)
![Python](https://img.shields.io/badge/python-3.12+-blue)
![MCP](https://img.shields.io/badge/MCP-1.0-purple)
# TP Model Context Protocol (MCP) - Agents LLM

## Description

Ce projet présente la mise en œuvre du **Model Context Protocol (MCP)** à travers plusieurs agents intelligents basés sur des modèles de langage (LLM). L'objectif est de permettre aux agents d'interagir avec des outils externes, des ressources et des serveurs distants afin d'étendre leurs capacités.

Réalisé dans le cadre du module **SMA et IAD** du Master **SDIA**.

---

## Objectifs du TP

* Comprendre le fonctionnement du protocole MCP.
* Créer un serveur MCP local exposant des outils et des ressources.
* Développer des agents capables d'utiliser ces outils.
* Interagir avec des serveurs MCP externes.
* Utiliser un modèle de langage local via Ollama.

---

## Structure du Projet

```text
TP_MCP/
├── mcp_local_server.py
├── agent_local.py
├── agent_time.py
├── agent_travel.py
├── README.md
└── .gitignore
```

### Description des fichiers

| Fichier             | Description                                                   |
| ------------------- | ------------------------------------------------------------- |
| mcp_local_server.py | Serveur MCP local contenant les outils, ressources et prompts |
| agent_local.py      | Agent connecté au serveur MCP local                           |
| agent_time.py       | Agent utilisant le serveur MCP Time                           |
| agent_travel.py     | Agent connecté à un serveur MCP distant                       |
| README.md           | Documentation du projet                                       |
| .gitignore          | Fichiers exclus du dépôt Git                                  |

---

## Technologies Utilisées

* Python 3.12+
* MCP (Model Context Protocol)
* LangChain
* LangChain MCP Adapters
* LangGraph
* Ollama
* Tavily API

---

## Installation

### Création de l'environnement virtuel

```bash
uv venv tp-mcp
```

### Activation de l'environnement

Sous Windows :

```bash
tp-mcp\Scripts\activate
```

### Installation des dépendances

```bash
uv pip install langchain
uv pip install langchain-ollama
uv pip install langchain-mcp-adapters
uv pip install tavily-python
uv pip install requests
uv pip install python-dotenv
uv pip install mcp
uv pip install mcp-server-time
uv pip install langgraph
```

---

## Configuration

Créer un fichier `.env` contenant :

```env
TAVILY_API_KEY=votre_cle_api
```

---

## Téléchargement du Modèle LLM

```bash
ollama pull llama3.2:3b
```

---

## Partie 1 : Serveur MCP Local

Le serveur local expose :

* Un outil de recherche web utilisant Tavily.
* Une ressource GitHub.
* Un prompt système.

### Exécution

Lancer le serveur :

```bash
python mcp_local_server.py
```

Puis lancer l'agent :

```bash
python agent_local.py
```

### Exemple

```text
Tell me about the langchain-mcp-adapters library
```

---

## Partie 2 : Serveur MCP Time

Cette partie utilise le serveur MCP Time permettant d'obtenir l'heure dans différents fuseaux horaires.

### Exécution

```bash
python agent_time.py
```

### Exemple

```text
What time is it in Japan?
```

---

## Partie 3 : Serveur MCP Distant

Connexion à un serveur MCP distant via HTTP afin d'effectuer des recherches de vols.

### Exécution

```bash
python agent_travel.py
```

### Exemple

```text
Get me a direct flight from Rabat to Agadir on August 31st
```

---

## Architecture Générale

```python
async def main():
    client = MultiServerMCPClient(...)
    tools = await client.get_tools()

    model = ChatOllama(
        model="llama3.2:3b"
    )

    agent = create_agent(
        model=model,
        tools=tools
    )

    response = await agent.ainvoke(...)
```

---

## Dépannage

### Erreur ModuleNotFoundError

```bash
uv pip install nom_du_module
```

### Modèle insuffisant

Si certaines requêtes échouent :

```bash
ollama pull llama3.1:8b
```

Puis remplacer le modèle dans les fichiers Python.

---

## Commandes Git Utiles

```bash
git status
git add .
git commit -m "Mise à jour du projet"
git push
git pull
```

---

## Auteur

Nom : Meriem Yafir

Formation : Master SDIA

Année Universitaire : 2025 - 2026

---

## Références

* Model Context Protocol (MCP)
* LangChain
* LangGraph
* Ollama
* Tavily API

---

Projet réalisé dans le cadre des travaux pratiques du module SMA et IAD.
