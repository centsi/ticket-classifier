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

|    |   ticket_id | clasification   | summary                                                                                   | resolved   | resolution                                                         | urgency   | customer                                                                                                                            |
|---:|------------:|:----------------|:------------------------------------------------------------------------------------------|:-----------|:-------------------------------------------------------------------|:----------|:------------------------------------------------------------------------------------------------------------------------------------|
|  0 |           1 | Hardware        | Customer reported a blank screen, but the PC was simply unplugged.                        | True       | Plugged in and verified working fine.                              | Low       | {'given_name': 'A', 'family_name': 'Customer', 'email': 'a.customer@customers.r.us', 'mobile': '555555555'}                         |
|  1 |           2 | Network         | Wi-Fi dropped in the back bedroom due to poor signal coverage.                            | True       | Moved the mesh node into the hallway to resolve the signal issue.  | Medium    | {'given_name': 'Cedar', 'family_name': 'Lane Studio', 'email': 'accounts@cedarlane.example.com', 'mobile': '+1 202 555 0101'}       |
|  2 |           3 | Network         | Complete loss of internet following a storm; fibre box shows red LOS light.               | False      | nan                                                                | High      | {'given_name': 'Harbour', 'family_name': 'Finch Workshop', 'email': 'office@harbourfinch.example.com', 'mobile': '+1 202 555 0102'} |
|  3 |           4 | Email           | Mail receiving stopped after domain moved to a new DNS provider due to missing MX record. | True       | Restored the mail provider's MX record and verified incoming mail. | High      | {'given_name': 'Northbank', 'family_name': 'Paper Co.', 'email': 'billing@northbank.example.com', 'mobile': '+1 202 555 0103'}      |
|  4 |           5 | Billing         | Customer saw two card charges for the same amount after a plan upgrade.                   | False      | nan                                                                | Medium    | {'given_name': 'Juniper', 'family_name': 'Court Services', 'email': 'admin@junipercourt.example.com', 'mobile': '+1 202 555 0104'}  |
|  5 |           6 | Portal          | Portal rejected password after reset due to browser cache/site data issues.               | True       | Cleared site data for the portal, allowing normal login to work.   | Low       | {'given_name': 'Cedar', 'family_name': 'Lane Studio', 'email': 'accounts@cedarlane.example.com', 'mobile': '+1 202 555 0101'}       |
|  6 |           7 | Voice           | Office phones ring on inbound calls, but there is no audio on either side.                | False      | nan                                                                | High      | {'given_name': 'Harbour', 'family_name': 'Finch Workshop', 'email': 'office@harbourfinch.example.com', 'mobile': '+1 202 555 0102'} |
|  7 |           8 | Billing         | Old invoice downloads from before account migration are empty zero-byte PDFs.             | False      | nan                                                                | Low       | {'given_name': 'Northbank', 'family_name': 'Paper Co.', 'email': 'billing@northbank.example.com', 'mobile': '+1 202 555 0103'}      |
|  8 |           9 | Account         | Request to update invoice delivery address to a new accounts email.                       | False      | nan                                                                | Low       | {'given_name': 'Juniper', 'family_name': 'Court Services', 'email': 'admin@junipercourt.example.com', 'mobile': '+1 202 555 0104'}  |


## Tests
Run the included tests using the pytest modue:

```bash
python -m pytest
```

Various tests require the flask server to be running. To avoid those use this command:

```bash
python -m pytest -m "not flask"
```

Currently one test requires the GOOGLE_API_KEY environment variable to be set. To avoid it use this command:

```bash
python -m pytest -m "not GOOGLE_API_KEY"
```
