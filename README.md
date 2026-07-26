# Research Agent

A Python project scaffold intended for a web-enabled research agent using LangGraph, Groq, and Tavily.

## Current status

The dependency configuration is present, but `main.py` currently prints a placeholder message. The LangGraph workflow, search tool, synthesis step, citations, tests, and evaluation are **not implemented yet**.

## Planned architecture

```text
User question
     ↓
LangGraph controller
     ├── decide whether search is needed
     ├── call Tavily
     ├── evaluate retrieved evidence
     └── synthesize a cited answer
```

## Setup

Requires Python 3.13 and [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/karthikmk007/Research-agent-.git
cd Research-agent-
uv sync
uv run python main.py
```

When implementation begins, store credentials in a local `.env` file and keep it out of version control.

```env
GROQ_API_KEY=replace_me
TAVILY_API_KEY=replace_me
```

## Definition of done

- a real LangGraph state and routing loop;
- Tavily search with source metadata;
- answers with verifiable citations;
- error handling and timeouts;
- tests with mocked network calls;
- an evaluation set covering factuality and citation quality.

Do not describe this repository as a functioning research agent until those pieces exist.
