# Research Agent

A LangGraph-powered AI research agent that uses Tavily search 
to answer questions with real-time web data.

## Stack
- LangGraph
- LangChain
- Groq (llama-3.1-8b-instant)
- Tavily Search API
- Python 3.13 / UV

## How It Works
ReAct loop — the agent decides whether to search the web 
or answer directly, then synthesizes results into a final response.

## Setup
```bash
uv venv && source .venv/bin/activate
uv add langgraph langchain langchain-groq langchain-tavily python-dotenv
```

Add your API keys to `.env`:
