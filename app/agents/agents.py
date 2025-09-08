from time import sleep
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage, ToolMessage
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from langgraph.config import get_stream_writer
from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode
from dotenv import load_dotenv

from app.configs.db.memory import graph_checkpointer
from app.schemas.agents import AgentState

load_dotenv()

graph = StateGraph(AgentState)

@tool
def add(a: int, b: int) -> int:
    """ This tool adds two numbers and returns their result"""
    stream_writer = get_stream_writer()
    stream_writer({"status": "running", "message": f"Adding {a} and {b} gives {a + b}"})

    sleep(10)
    stream_writer({"status": "done", "message": f"Done adding {a} and {b}"})
    return a + b

@tool
def multiply(a: int, b: int) -> int:
    """ This tool multiplies two numbers and returns their result"""
    stream_writer = get_stream_writer()
    stream_writer({"status": "running", "message": f"Multiplying {a} and {b} gives {a * b}"})

    sleep(10)
    stream_writer({"status": "done", "message": f"Done multiplying {a} and {b}"})

    return a * b

tools = [add, multiply]

def process(state: AgentState) -> AgentState:
    llm = ChatOpenAI(
        model='gpt-4o',
        temperature=0
    ).bind_tools(tools)

    system_prompt = SystemMessage(
        content="You are a helpful assistant."
    )

    response = llm.invoke([system_prompt] + state.messages)

    state.messages = [response]

    return state

def should_continue(state: AgentState) -> str:
    last_message = state.messages[-1]

    if isinstance(last_message, AIMessage) and last_message.tool_calls:
        return "tools"

    return END


graph.add_node('process', process)
graph.add_node('tools', ToolNode(tools=tools))

graph.add_edge(START, 'process')
graph.add_conditional_edges('process', should_continue, ['tools', END])
graph.add_edge('tools', 'process')


agent = graph.compile(checkpointer=graph_checkpointer)


