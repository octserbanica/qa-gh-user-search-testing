
import requests

BASE_URL = "https://api.github.com"

def get_user(username):
    return requests.get(f"{BASE_URL}/users/{username}")
