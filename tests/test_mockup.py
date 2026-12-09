import pytest
import mockup_data
import pandas as pd

@pytest.mark.mockup
def test_mockup_get_tickets():
    df = mockup_data.get_tickets()
    assert isinstance(df,pd.DataFrame)
    assert df.shape[0] > 0
    customer_1 = df[df['customer_id'] == 1]
    assert customer_1.shape[0] == 1


@pytest.mark.mockup
def test_mockup_get_customers():
    df = mockup_data.get_customers()
    assert isinstance(df,pd.DataFrame)
    assert df.shape[0] > 0
    customer_1 = df[df['id'] == 1]
    assert customer_1.shape[0] > 0