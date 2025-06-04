import requests
import os

BASE_URL = "https://api.github.com"

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")


def github_request(endpoint, params=None):
    headers = {
        "Accept": "application/vnd.github+json",
    }

    if GITHUB_TOKEN:
        headers["Authorization"] = f"Bearer {GITHUB_TOKEN}"

    url = f"{BASE_URL}{endpoint}"

    response = requests.get(url, headers=headers, params=params)

    response.raise_for_status()

    return response.json()