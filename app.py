from flask import Flask, Response, jsonify
import pandas as pd
from mockup_data import get_customers

app = Flask(__name__)

df_customers = get_customers()

@app.route('/ticket-classifier/api/v1.0/get_customer_from_id/<id>', methods=['GET'])
def get_customer_by_id(id:int) -> tuple[Response, int]:
    """Looks up the customer ID in the mocked up DataFrame and returns the details in a JSON string if found.
    
    Args:
        id: The customer ID to search for.
    
    Returns:
        A tuple with the response in JSON format and the status code.
    """
    customer = df_customers[df_customers['id'] == int(id)]

    match customer.shape[0]:
        case 1:
            return jsonify(customer.iloc[0].to_dict()), 200
        case 0:
            return jsonify({"error": f"Customer with ID {id} not found"}), 404
        case _:
            return jsonify({"error": f"Found multiple customers with the ID {id}"}), 500


if __name__ == "__main__":
    get_customer_by_id(1)