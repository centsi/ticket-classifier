import tickets
import langgraph
from langchain.tools import tool
from langchain.chat_models import init_chat_model
import os

def main():
    model = init_chat_model(
        "gpt-5-nano",
        temperature=0
    )

    model_with_tools = model.bind_tools([get_customer_from_id])

    df = tickets.get_tickets()


@tool
def get_customer_from_id(id:int) -> str|None:
    """Returns the customer name given their customer ID"""
    return None
    # Lookup customer from another mockup df


if __name__ == '__main__':
    main()