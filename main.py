import requests
from typing import Optional


class GitHubClient:
    URL = "https://api.github.com/users/moataz0000/events"

    def __init__(self, username: str):
        self.username = username

    

    def fetch_activity(self, limit: Optional[int] = None):
        URL = f"https://api.github.com/users/{self.username}/events"

        request = requests.get(url=URL)
        request.raise_for_status()
        events = request.json()
        return events[:limit] if limit else events





obj = GitHubClient(username="moataz0000")

print(obj.fetch_activity())