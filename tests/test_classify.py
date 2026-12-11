import pytest
import pandas as pd
import classify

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
