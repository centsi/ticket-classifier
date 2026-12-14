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

Here are sample inputs and outputs from the classify.classify_tickets() function:

TODO: Json and markdown table for inout and output

---
### Input
All the input data can be seen in the file mockup_data.py.


---
--Output--

## Tests
Run the included tests using the pytest modue:

```bash
python -m pytest
```

Various tests require the flask server to be running. To avoid those use this command:

```bash
python -m pytest -k "NOT flask"
```
