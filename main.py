
from typing import Literal
from langchain.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.tools import tool
from langgraph.prebuilt import ToolNode
from langgraph.graph import StateGraph, MessagesState
from dotenv import load_dotenv

load_dotenv()


# @tool
# def search(query: str):
#     """Call to surf the web."""
#     if "sf" in query.lower() or "san francisco" in query.lower():
#         return "It's 60 degrees and foggy."

#     return "No information found."


# Initialize Gemini
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash",
    temperature=0
)

# # Bind tools to Gemini
# tools = [search]
# llm_with_tools = llm.bind_tools(tools)
# # Test Gemini + LangSmith tracing

response = llm.invoke(
    [HumanMessage(content="What is LangGraph?")]
)

print(response.content)