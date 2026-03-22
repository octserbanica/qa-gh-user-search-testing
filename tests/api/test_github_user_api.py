
from utils.api_client import get_user

def test_valid_user_api():
    response = get_user("torvalds")

    assert response.status_code == 200
    assert response.json()["login"] == "torvalds"
