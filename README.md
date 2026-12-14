# ticket-classifier
Mockup classifier showcasing skills.

Support-ticket triage prototype: classifies and summarises synthetic tickets, looks up customers through a Flask API, and returns validated results.

## Installation
Clone the repository and install dependencies:
```bash
git clone https://github.com/centsi/ticket-classifier.git
cd ticket-classifier
pip install -r requirements.txt
```

## Usage
1. Add a Google Gemini authentication token to the environment:
```bash
export GOOGLE_API_KEY="<your key>"
```

2. Launch the flask server:
```bash
flask run
```

3. Launch the classifier:
```bash
python classify.py
```

## Results

---
### Input
All the input data can be seen in the file mockup_data.py.


---
### Output
Here are the results from running the classifier with the current data:

|    |   ticket_id | clasification   | summary                                                                                                                        | customer                                                                                                                            |
|---:|------------:|:----------------|:-------------------------------------------------------------------------------------------------------------------------------|:------------------------------------------------------------------------------------------------------------------------------------|
|  0 |           1 | Hardware        | Customer reported a blank screen because the PC was unplugged; resolved by plugging it in.                                     | {'given_name': 'A', 'family_name': 'Customer', 'email': 'a.customer@customers.r.us', 'mobile': '555555555'}                         |
|  1 |           2 | Network         | Wi-Fi drops in the back bedroom due to weak signal; resolved by moving the mesh node into the hallway.                         | {'given_name': 'Cedar', 'family_name': 'Lane Studio', 'email': 'accounts@cedarlane.example.com', 'mobile': '+1 202 555 0101'}       |
|  2 |           3 | Network         | Total internet loss due to a red LOS fibre box light after a storm; escalated to the network team.                             | {'given_name': 'Harbour', 'family_name': 'Finch Workshop', 'email': 'office@harbourfinch.example.com', 'mobile': '+1 202 555 0102'} |
|  3 |           4 | Email           | Unable to receive mail after a DNS move because the MX record was missing; resolved by restoring the MX record.                | {'given_name': 'Northbank', 'family_name': 'Paper Co.', 'email': 'billing@northbank.example.com', 'mobile': '+1 202 555 0103'}      |
|  4 |           5 | Billing         | Customer sees two card charges after an upgrade while only one invoice appears in the portal; pending settlement confirmation. | {'given_name': 'Juniper', 'family_name': 'Court Services', 'email': 'admin@junipercourt.example.com', 'mobile': '+1 202 555 0104'}  |
|  5 |           6 | Authentication  | Portal rejects password after reset in normal browser due to site data issues; resolved by clearing site data.                 | {'given_name': 'Cedar', 'family_name': 'Lane Studio', 'email': 'accounts@cedarlane.example.com', 'mobile': '+1 202 555 0101'}       |
|  6 |           7 | VoIP            | Office phones ring on inbound calls but have no audio following a router replacement; under investigation by the voice team.   | {'given_name': 'Harbour', 'family_name': 'Finch Workshop', 'email': 'office@harbourfinch.example.com', 'mobile': '+1 202 555 0102'} |
|  7 |           8 | Billing         | Old pre-migration invoice downloads are empty zero-byte PDFs; passed to the migration team for archive comparison.             | {'given_name': 'Northbank', 'family_name': 'Paper Co.', 'email': 'billing@northbank.example.com', 'mobile': '+1 202 555 0103'}      |
|  8 |           9 | Billing         | Account holder requests future invoices to be sent to a new accounts address.                                                  | {'given_name': 'Juniper', 'family_name': 'Court Services', 'email': 'admin@junipercourt.example.com', 'mobile': '+1 202 555 0104'}  |

## Tests
Run the included tests using the pytest modue:

```bash
python -m pytest
```

Various tests require the flask server to be running. To avoid those use this command:

```bash
python -m pytest -k "NOT flask"
```
