import pandas as pd
from datetime import datetime

def get_tickets() -> pd.DataFrame:
    """Returns a DataFrame of made up trouble tickets."""
    return pd.DataFrame([
        {
            'id': 1,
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
        },
        {
            'id': 2,
            'title': "Wi-Fi drops in the back bedroom",
            'description': "Video calls freeze in the back bedroom. The same laptop works beside the router and a wired desktop stays online.",
            'createdOn': datetime(2026, 1, 3, 8),
            'status': "Closed",
            'owner': "Maya",
            'steps': [
                {
                    'descrption': "Wired ping stayed stable during the drop. The laptop showed a weak signal in the bedroom.",
                    'date': datetime(2026, 1, 3, 9, 20)
                },
                {
                    'descrption': "Moved the mesh node into the hallway. The customer completed a 20-minute call without a drop.",
                    'date': datetime(2026, 1, 3, 11, 10)
                }
            ],
            'customer_id': 101
        },
        {
            'id': 3,
            'title': "No internet since the storm",
            'description': "All devices, including the wired till, lost internet overnight. The router powers up but the fibre box shows a red LOS light.",
            'createdOn': datetime(2026, 1, 4, 8),
            'status': "Escalated",
            'owner': "Alex",
            'steps': [
                {
                    'descrption': "Confirmed the fibre box still showed loss of signal after a restart. No other customers in the building have reported a fault.",
                    'date': datetime(2026, 1, 4, 8, 45)
                },
                {
                    'descrption': "Sent the line readings to the network team. No restoration time has been confirmed.",
                    'date': datetime(2026, 1, 4, 9, 15)
                }
            ],
            'customer_id': 102
        },
        {
            'id': 4,
            'title': "Can browse websites but not receive mail",
            'description': "Web browsing works. The office mailbox stopped receiving new messages after the domain was moved to a new DNS provider.",
            'createdOn': datetime(2026, 1, 5, 8),
            'status': "Closed",
            'owner': "Irene",
            'steps': [
                {
                    'descrption': "The new DNS zone had no MX record. The mailbox itself was accessible in webmail.",
                    'date': datetime(2026, 1, 5, 10, 5)
                },
                {
                    'descrption': "Restored the mail provider's MX record and confirmed an external test message arrived.",
                    'date': datetime(2026, 1, 5, 12, 35)
                }
            ],
            'customer_id': 103
        },
        {
            'id': 5,
            'title': "Two charges for the January upgrade",
            'description': "The customer sees two card charges for the same amount after changing plan. Only one invoice appears in the portal.",
            'createdOn': datetime(2026, 1, 6, 8),
            'status': "Open",
            'owner': "Maya",
            'steps': [
                {
                    'descrption': "Matched one payment to the invoice. The second appears pending on the customer's statement; settlement has not been confirmed.",
                    'date': datetime(2026, 1, 6, 10, 20)
                }
            ],
            'customer_id': 104
        },
        {
            'id': 6,
            'title': "Portal rejects my password after reset",
            'description': "The reset email arrives and the new password works in a private window, but the normal browser returns to the login page.",
            'createdOn': datetime(2026, 1, 7, 8),
            'status': "Closed",
            'owner': "Alex",
            'steps': [
                {
                    'descrption': "Confirmed the customer could log in from a private window. Other users were unaffected.",
                    'date': datetime(2026, 1, 7, 13, 10)
                },
                {
                    'descrption': "Cleared site data for the portal only; normal login then worked.",
                    'date': datetime(2026, 1, 7, 13, 30)
                }
            ],
            'customer_id': 101
        },
        {
            'id': 7,
            'title': "Office phones ring but there is no audio",
            'description': "Incoming calls connect, but neither side can hear the other. Web access and outbound calls are unaffected. A router was replaced yesterday.",
            'createdOn': datetime(2026, 1, 8, 8),
            'status': "Investigating",
            'owner': "Irene",
            'steps': [
                {
                    'descrption': "Reproduced the issue on two handsets during inbound test calls.",
                    'date': datetime(2026, 1, 8, 9, 20)
                },
                {
                    'descrption': "Sent call timestamps to the voice team. The cause has not been confirmed.",
                    'date': datetime(2026, 1, 8, 11, 40)
                }
            ],
            'customer_id': 102
        },
        {
            'id': 8,
            'title': "Old invoice downloads are empty",
            'description': "Invoices from before the account migration are listed, but two open as zero-byte PDFs. New invoices download correctly.",
            'createdOn': datetime(2026, 1, 9, 8),
            'status': "Escalated",
            'owner': "Maya",
            'steps': [
                {
                    'descrption': "Reproduced the two old downloads from the support account. A current invoice downloaded normally.",
                    'date': datetime(2026, 1, 9, 12, 15)
                },
                {
                    'descrption': "Passed both document references to the migration team for comparison with the source archive.",
                    'date': datetime(2026, 1, 9, 12, 45)
                }
            ],
            'customer_id': 103
        },
        {
            'id': 9,
            'title': "Please update where invoices are sent",
            'description': "The account holder wants future invoices sent to a new accounts address. They say the old mailbox will close at the end of the month.",
            'createdOn': datetime(2026, 1, 10, 8),
            'status': "Open",
            'owner': "Alex",
            'steps': [],
            'customer_id': 104
        }
    ])


def get_customers() -> pd.DataFrame:
    """Returns a DataFrame of made up customers."""
    return pd.DataFrame([
        {
            'id': 1,
            'name': 'A Customer',
            'contacts': {
                'email': 'a.customer@customers.r.us',
                'mobile': '555555555'
            }
        },
        {
            'id': 101,
            'name': "Cedar Lane Studio",
            'contacts': {
                'email': "accounts@cedarlane.example.com",
                'mobile': "+1 202 555 0101"
            }
        },
        {
            'id': 102,
            'name': "Harbour Finch Workshop",
            'contacts': {
                'email': "office@harbourfinch.example.com",
                'mobile': "+1 202 555 0102"
            }
        },
        {
            'id': 103,
            'name': "Northbank Paper Co.",
            'contacts': {
                'email': "billing@northbank.example.com",
                'mobile': "+1 202 555 0103"
            }
        },
        {
            'id': 104,
            'name': "Juniper Court Services",
            'contacts': {
                'email': "admin@junipercourt.example.com",
                'mobile': "+1 202 555 0104"
            }
        }
    ])
