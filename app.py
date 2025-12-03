from langgraph.graph import START, END, StateGraph, MessagesState
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()

llm = ChatGroq(model = "llama-3.3-70b-versatile")

sys_msg = SystemMessage(content = "You are an AI that solves problems by thinking step by step")

builder = StateGraph(MessagesState)

def reason_node(state: MessagesState):
    """
    LLM generates a chain-of-thought for the given user question
    """

    prompt_messages = [sys_msg] + state["messages"]
    response = llm.invoke(prompt_messages)

    # Add LLM response to state
    return {"messages": state["messages"] + [response]}


builder.add_node("reason", reason_node)
builder.set_entry_point("reason")
builder.add_edge("reason", END)

graph = builder.compile()

messages = [HumanMessage(content="If I have 3 apples and I buy 4 more, then triple that amount, what is the final number of apples?")]

result = graph.invoke({"messages" : messages})

for m in result["messages"]:
    m.pretty_print()