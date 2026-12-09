import pandas as pd
from datetime import datetime

def get_tickets():
    return pd.DataFrame([
        {
            'title': 'Blank screen',
            'description': "The PC isn't doing anything",
            'createdOn': datetime(2026,1,1),
            'status': 'Closed',
            'owner': 'Lawrence',
            'steps': [
                {
                    'descrption': 'Plugged in. Works fine.',
                    'date': datetime(2026,1,1,9)
                }
            ],
            'customer_id': 1
        }
    ])


def get_customers():
    return pd.DataFrame([
        {
            'id': 1,
            'name': 'A Customer',
            'contacts': {
                'email': 'a.customer@customers.r.us',
                'mobile': '555555555'
            }
        }
    ])