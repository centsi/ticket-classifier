import asyncio
import operator
from typing import Annotated, List, Literal, TypedDict
from langchain.agents import create_agent
from langchain.messages import AIMessage, AnyMessage, HumanMessage, SystemMessage, ToolMessage
from langgraph.graph import END, START, StateGraph
import pandas as pd
from pydantic import BaseModel
import mockup_data
import langgraph
from langchain.tools import tool
from langchain.chat_models import init_chat_model
import requests

class MessagesState(TypedDict):
    messages: Annotated[list[AnyMessage], operator.add]
    llm_calls: int


class Customer(BaseModel):
    given_name: str
    family_name: str
    email: str
    mobile: str


class TicketResult(BaseModel):
    clasification: str
    summary: str
    customer: Customer


class TicketResults(BaseModel):
    results: List[TicketResult]
    

# model = init_chat_model(
#     "gpt-5-nano",
#     temperature=0
# )

# model.invoke("Say hello")
# pass


@tool
def get_customer_by_id(id:int) -> dict:
    """Returns the customer name given their customer ID.
    
    Args:
        id: The ID of the customer to lookup.

    Returns:
        A dict containing either the customer record.

    Raises:
        requests.exceptions.RequestException: If the request fails or the server returns a 4xx or 5xx response.
    """
    response = requests.get(f'http://127.0.0.1:5000/ticket-classifier/api/v1.0/get_customer_from_id/{id}')
    response.raise_for_status()
    result = response.json()
    return result


tools = [get_customer_by_id]
# tools_by_name = {tool.name: tool for tool in tools}
# model_with_tools = model.bind_tools(tools)


# def llm_call(state: dict):
#     """LLM decides whether to call a tool or not"""

#     return {
#         "messages": [
#             model_with_tools.invoke(
#                 [
#                     SystemMessage(
#                         content="You are a helpful assistant tasked with classifying and summarizing tickets and looking up the associated customer."
#                     )
#                 ]
#                 + state["messages"]
#             )
#         ],
#         "llm_calls": state.get('llm_calls', 0) + 1
#     }


# def tool_node(state: dict):
#     """Performs the tool call"""

#     result = []
#     for tool_call in state["messages"][-1].tool_calls:
#         tool = tools_by_name[tool_call["name"]]
#         observation = tool.invoke(tool_call["args"])
#         result.append(ToolMessage(content=observation, tool_call_id=tool_call["id"]))
#     return {"messages": result}


# def should_continue(state: MessagesState) -> Literal["tool_node", END]:
#     """Decide if we should continue the loop or stop based upon whether the LLM made a tool call"""

#     messages = state["messages"]
#     last_message = messages[-1]

#     # If the LLM makes a tool call, then perform an action
#     if last_message.tool_calls:
#         return "tool_node"

#     # Otherwise, we stop (reply to the user)
#     return END

def classify_tickets(df: pd.DataFrame) -> pd.DataFrame:


    model = init_chat_model(
        model="gemini-3.5-flash-lite",
        model_provider="google_genai"
    )

    agent = create_agent(
        model=model,
        tools=tools,
        response_format=TicketResults
    )


    # Build workflow
    # agent_builder = StateGraph(MessagesState)

    # # Add nodes
    # agent_builder.add_node("agent", agent)
    # # agent_builder.add_node("tool_node", tool_node)

    # # Add edges to connect nodes
    # agent_builder.add_edge(START, "agent")
    # agent_builder.add_edge("agent", END)
    # agent_builder.add_conditional_edges(
    #     "llm_call",
    #     should_continue,
    #     ["tool_node", END]
    # )
    # agent_builder.add_edge("tool_node", "llm_call")

    # Compile the agent
    # agent = agent_builder.compile(
    #     reponse_format = {}
    # )

    messages = [
        HumanMessage(content="Please classify and summarize the following tickets and find the correct customer."),
        HumanMessage(content=df.to_json(date_format="iso"))
    ]
    messages = agent.invoke({"messages": messages},stream_mode='values')

    response = next(filter(lambda m: isinstance(m,AIMessage),reversed(messages['messages'])))
    result = TicketResults.model_validate_json(response.content[0]['text'])
    df_result = pd.DataFrame([res.model_dump() for res in result.results])
    return df_result


# async def test():
#     response = await get_customer_by_id.ainvoke({"id":1})


if __name__ == '__main__':
    df = mockup_data.get_tickets()
    df_res = classify_tickets(df)
    pass
    