import pytest
import requests

@pytest.mark.flask
def test_api_get_customer_by_id():
    response = requests.get(f'http://127.0.0.1:5000/ticket-classifier/api/v1.0/get_customer_from_id/1')
    assert response.status_code == 200

    result = response.json()
    assert isinstance(result,dict)
    assert 'error' not in result
    assert 'id' in result

