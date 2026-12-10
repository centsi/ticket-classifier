from flask import Flask, jsonify
import pandas as pd
from mockup_data import get_customers

app = Flask(__name__)

df_customers = get_customers()

@app.route('/ticket-classifier/api/v1.0/get_customer_from_id/<id>', methods=['GET'])
def get_customer_by_id(id:int) -> str|None:
    customer = df_customers[df_customers['id'] == int(id)]

    match customer.shape[0]:
        case 1:
            return jsonify(customer.iloc[0].to_dict())
        case 0:
            return jsonify({"error": f"Customer with ID {id} not found"}), 404
        case _:
            return jsonify({"error": f"Found multiple customers with the ID {id}"}), 500


if __name__ == "__main__":
    get_customer_by_id(1)