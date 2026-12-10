import asyncio

import mockup_data
import langgraph
from langchain.tools import tool
from langchain.chat_models import init_chat_model
import requests

def main():
    model = init_chat_model(
        "gpt-5-nano",
        temperature=0
    )

    model_with_tools = model.bind_tools([get_customer_by_id])

    df = mockup_data.get_tickets()


@tool
def get_customer_by_id(id:int) -> dict|None:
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


async def test():
    response = await get_customer_by_id.ainvoke({"id":1})


if __name__ == '__main__':
    asyncio.run(test())
    