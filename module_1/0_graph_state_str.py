
from typing import Literal
from langgraph.graph import StateGraph, START, END
from dotenv import load_dotenv

load_dotenv()


# Node
def greeting(state: str) -> str:
    return state + " Welcome yr !"


# Build graph
builder = StateGraph(str)

# Add node
builder.add_node("greeting", greeting)

# Add edges
builder.add_edge(START, "greeting")
builder.add_edge("greeting", END)

# Compile
graph = builder.compile()

