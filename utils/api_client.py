import requests

BASE_URL = "https://api.github.com"
HEADERS = {"Accept": "application/vnd.github+json"}
TIMEOUT_S = 15


def get_user(username: str) -> requests.Response:
    return requests.get(f"{BASE_URL}/users/{username}", headers=HEADERS, timeout=TIMEOUT_S)


def get_user_repos(username: str, per_page: int = 5) -> requests.Response:
    return requests.get(
        f"{BASE_URL}/users/{username}/repos", params={"per_page": per_page}, headers=HEADERS, timeout=TIMEOUT_S
    )
