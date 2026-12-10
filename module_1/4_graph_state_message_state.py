
# check Mural for Messages state explanation
from langgraph.graph import StateGraph, START, END, MessagesState
from typing_extensions import TypedDict
from langchain_core.messages import AnyMessage
from typing import List, Annotated
from langgraph.graph.message import add_messages
from langchain_google_genai import ChatGoogleGenerativeAI

"""
# state 
class MessagesState(TypedDict):
    messages: Annotated[List[AnyMessage], add_messages]
"""

model_llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash",
    temperature=0
)

# nodes
def chat(state: MessagesState) -> MessagesState:
    return {"messages": [model_llm.invoke(state["messages"])]}

# edges

# create our graph
builder = StateGraph(MessagesState)

builder.add_node("chat", chat)

builder.add_edge(START, "chat")
builder.add_edge("chat", END)

graph = builder.compile()
