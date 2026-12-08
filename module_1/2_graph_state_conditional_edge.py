from langgraph.graph import StateGraph, START, END
from typing import TypedDict, Literal
#state
class State(TypedDict):
    graph_str:str

#node
def node1(state: State)-> State:
    """this will greet our user"""
    return {"graph_str": state["graph_str"] + " Welcome yr !"}

def node2(state: State)-> State:
    """this will say say thid to our user"""
    return {"graph_str": state["graph_str"] + " I am in node2 "}

def node3(state: State)-> State:
    """this will say say thid to our user"""
    return {"graph_str": state["graph_str"] + " I am in node3 "}


#edge
def next_step(state: State)-> Literal["node2", "node3"]:
    """this will decide which node to go next"""
    state_str=state["graph_str"]
    array_state_str=state_str.split(" ")
    if array_state_str[0]=="hello":
        return "node2"
    return "node3"

#putting graph together
builder=StateGraph(State)
builder.add_node("node1", node1)
builder.add_node("node2", node2)
builder.add_node("node3", node3)
builder.add_edge(START, "node1")
builder.add_conditional_edges("node1", next_step)
builder.add_edge("node2", END)
builder.add_edge("node3", END)

graph=builder.compile()
