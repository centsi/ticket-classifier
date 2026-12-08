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
            ]
        }
    ])