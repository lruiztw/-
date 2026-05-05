from dataclasses import dataclass
import requests


@dataclass
class GitHubArtifact:
    path: str
    sha256: str
    size: int
    url: str


class GitHubModpackClient:
    def __init__(self, repo: str, token: str | None = None) -> None:
        self.repo = repo
        self.token = token
        self.api = f"https://api.github.com/repos/{repo}"

    def _headers(self) -> dict:
        headers = {"Accept": "application/vnd.github+json"}
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        return headers

    def fetch_manifest(self, channel: str = "stable") -> dict:
        url = f"{self.api}/contents/manifest.json"
        response = requests.get(url, headers=self._headers(), timeout=30)
        response.raise_for_status()
        download_url = response.json()["download_url"]
        manifest_resp = requests.get(download_url, timeout=30)
        manifest_resp.raise_for_status()
        return manifest_resp.json()
