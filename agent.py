import os
from typing import Annotated
from dotenv import load_dotenv
from typing_extensions import TypedDict

from langchain_groq import ChatGroq
from langchain_tavily import TavilySearch
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition

load_dotenv()

# ── 1. State ──────────────────────────────────────────────
class State(TypedDict):
    messages: Annotated[list, add_messages]

# ── 2. LLM + Tools ───────────────────────────────────────
llm = ChatGroq(model="llama-3.1-8b-instant")
search_tool = TavilySearch(max_results=3)
tools = [search_tool]
llm_with_tools = llm.bind_tools(tools)

# ── 3. Nodes ──────────────────────────────────────────────
def chatbot(state: State):
    return {"messages": [llm_with_tools.invoke(state["messages"])]}

tool_node = ToolNode(tools=tools)

# ── 4. Graph ──────────────────────────────────────────────
builder = StateGraph(State)
builder.add_node("chatbot", chatbot)
builder.add_node("tools", tool_node)

builder.add_edge(START, "chatbot")
builder.add_conditional_edges("chatbot", tools_condition)
builder.add_edge("tools", "chatbot")

graph = builder.compile()

# ── 5. Run ────────────────────────────────────────────────
if __name__ == "__main__":
    query = input("What do you want to research? ")
    result = graph.invoke({
        "messages": [{"role": "user", "content": query}]
    })
    print("\n--- Result ---")
    print(result["messages"][-1].content)