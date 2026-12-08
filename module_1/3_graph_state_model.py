
from langgraph.graph import StateGraph, START, END
from typing import TypedDict, Literal, NotRequired
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model_llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash",
    temperature=0
)


class State(TypedDict):
    graph_int: NotRequired[int]
    graph_str: str


# Nodes
def node1(state: State) -> State:
    """Ask Gemini to pick a number between 2 and 3."""

    model_response = model_llm.invoke(
        "Pick a number 2 or 3. "
        "Only return the number without explanation."
    )

    # Extract text from Gemini response
    response_text = model_response.text.strip()

    try:
        number = int(response_text)
    except (ValueError, TypeError):
        number = 0

    if number not in (2, 3):
        number = 0

    return {
        "graph_int": number,
        "graph_str": state["graph_str"] + " passed by node 1 "
    }


def node2(state: State) -> State:
    return {
        "graph_int": state["graph_int"],
        "graph_str": state["graph_str"] + " passed by node 2 "
    }


def node3(state: State) -> State:
    return {
        "graph_int": state["graph_int"],
        "graph_str": state["graph_str"] + " passed by node 3 "
    }


# Conditional edge
def next_step(state: State) -> Literal["node2", "node3", "__end__"]:
    """Decide which node to execute next."""

    if state["graph_int"] == 2:
        return "node2"

    elif state["graph_int"] == 3:
        return "node3"

    else:
        return END


# Build graph
builder = StateGraph(State)

builder.add_node("node1", node1)
builder.add_node("node2", node2)
builder.add_node("node3", node3)

builder.add_edge(START, "node1")

builder.add_conditional_edges("node1", next_step)

builder.add_edge("node2", END)
builder.add_edge("node3", END)


# Compile
graph = builder.compile()
