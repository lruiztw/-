from dataclasses import dataclass
from pathlib import Path
import requests

from opencloud_launcher.security.hashing import sha256_of_file


@dataclass
class UpdateAction:
    path: str
    url: str
    sha256: str


class UpdateService:
    def __init__(self, game_dir: Path, github_client, channel: str = "stable") -> None:
        self.game_dir = game_dir
        self.github_client = github_client
        self.channel = channel
        self.game_dir.mkdir(parents=True, exist_ok=True)

    def fetch_remote_manifest(self) -> dict:
        return self.github_client.fetch_manifest(self.channel)

    def build_delta_plan(self, manifest: dict) -> list[UpdateAction]:
        actions: list[UpdateAction] = []
        for entry in manifest.get("files", []):
            target = self.game_dir / entry["path"]
            if not target.exists() or sha256_of_file(target) != entry["sha256"]:
                actions.append(
                    UpdateAction(path=entry["path"], url=entry["url"], sha256=entry["sha256"])
                )
        return actions

    def apply_plan(self, actions: list[UpdateAction]) -> None:
        for action in actions:
            target = self.game_dir / action.path
            target.parent.mkdir(parents=True, exist_ok=True)
            data = requests.get(action.url, timeout=60)
            data.raise_for_status()
            target.write_bytes(data.content)
            if sha256_of_file(target) != action.sha256:
                target.unlink(missing_ok=True)
                raise ValueError(f"Hash inválido para {action.path}")
