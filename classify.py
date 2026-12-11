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
from langchain.agents.middleware.types import InputAgentState

class MessagesState(TypedDict):
    messages: Annotated[list[AnyMessage], operator.add]
    llm_calls: int


class Customer(BaseModel):
    given_name: str
    family_name: str
    email: str
    mobile: str


class TicketResult(BaseModel):
    ticket_id: int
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


def classify_tickets(df: pd.DataFrame) -> pd.DataFrame:
    """Asks the model to classify and summarize the tickets in the given DataFrame with a structured response which is then converted back into a DataFrame.
    
    Args:
        df: A DataFrame containing the tickets to classify and summarize.
        
    Returns:
        A DataFrame with the results.
        
    Raises:
        """


    model = init_chat_model(
        model="gemini-3.5-flash-lite",
        model_provider="google_genai"
    )

    agent = create_agent(
        model=model,
        tools=tools,
        response_format=TicketResults
    )

    messages = InputAgentState(messages=[
        HumanMessage(content="Please classify and summarize the following tickets and find the correct customer."),
        HumanMessage(content=df.to_json(date_format="iso"))
    ])
    messages = agent.invoke(messages,stream_mode='values')

    response = messages['structured_response']
    # result = TicketResults.model_validate_json(response.content[0]['text'])
    df_result = pd.DataFrame([res.model_dump() for res in response.results])
    return df_result


# async def test():
#     response = await get_customer_by_id.ainvoke({"id":1})


if __name__ == '__main__':
    df = mockup_data.get_tickets()
    df_res = classify_tickets(df)
    df_full = pd.merge(df, df_res, left_on='id', right_on='ticket_id', how='left')
    print(df_full)
    pass
    