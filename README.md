# Web Research Agent

A Python prototype that uses a tool-calling LLM to decide when to search the web, retrieve evidence and generate a response. Built with LangGraph, Groq and Tavily.

**Status:** Implemented graph and interactive CLI in `agent.py`; live provider calls and factual accuracy have not been independently validated.

## Architecture

```mermaid
flowchart TD
    A[User question] --> B[Groq LLM]
    B --> C{Tool call?}
    C -->|Yes| D[Tavily web search]
    D --> B
    C -->|No| E[Final response]
```

The LangGraph state stores conversation messages. A conditional edge routes model tool calls to a ToolNode, then returns results to the model. The search tool requests up to three results per call.

## Quick start

Requires Python 3.13+ and [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/karthikmk007/Research-agent-.git
cd Research-agent-
uv sync
cp .env.example .env
```

Set your own provider credentials in `.env` (never commit them), then run:

```bash
uv run python agent.py
```

Example input: `What are the tradeoffs between keyword retrieval and vector retrieval?`

The configured model is `llama-3.1-8b-instant`. Provider access and model availability may vary. `main.py` is a placeholder, not the agent entry point.

## What this demonstrates

- Graph-based orchestration and conditional routing
- LLM tool binding and web retrieval
- Stateful message handling
- Reproducible dependency management using uv

## Engineering limitations

The agent does not yet guarantee citations, validate retrieved claims, implement explicit timeouts or maintain an evaluation suite. Before production use, add citation validation, bounded execution, robust error handling and tests with mocked provider calls.
