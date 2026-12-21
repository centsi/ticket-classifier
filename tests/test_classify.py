import pytest
import pandas as pd
import classify

@pytest.mark.GOOGLE_API_KEY
@pytest.mark.flask
def test_classify_tickets():
    # Get mock tickets
    df_tickets = classify.mockup_data.get_tickets()

    # Classify tickets
    df_result = classify.classify_tickets(df_tickets)

    # Check that the result is a DataFrame
    assert isinstance(df_result, pd.DataFrame)

    # Check that the result has the expected columns
    # expected_columns = ['title', 'description', 'createdOn', 'status', 'owner', 'steps', 'customer_id']
    # for col in expected_columns:
    #     assert col in df_result.columns

    # Check that the result has the same number of rows as the input
    assert df_result.shape[0] == df_tickets.shape[0]


@pytest.mark.flask
def test_tool_get_customer_by_id():
    # Test the get_customer_by_id tool with a valid ID
    response = classify.get_customer_by_id.invoke({"id": 1})
    assert isinstance(response, dict)


# TODO Make the tests show engineering judgement. The classifier test checks the row count, not the category or customer. Add a few labelled examples and a missing-customer case that never invents a match. Since the ticket already contains a customer ID, I’d do that lookup in Python and let the model classify and summarise. Use Flask’s test client (https://flask.palletsprojects.com/en/stable/testing/?utm_source=chatgpt.com) for route tests and put the no-key tests in GitHub Actions.