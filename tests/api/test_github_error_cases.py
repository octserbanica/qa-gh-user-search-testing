
from utils.api_client import get_user

def test_invalid_user_api():
    response = get_user("user_that_should_not_exist_123123")

    assert response.status_code == 404
