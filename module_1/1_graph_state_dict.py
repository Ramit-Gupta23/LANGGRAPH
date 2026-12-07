from langgraph.graph import StateGraph, START, END

#state
class State:
    graph_str:str


#node
def greeting(state: State) -> State:
    # take dict return dict
    return {"graph_str": state["graph_str"] + " Welcome yr !"}

# graph together
builder = StateGraph(State)

builder.add_node("greeting", greeting) 


builder.add_edge(START, "greeting")
builder.add_edge("greeting", END)

graph=builder.compile()