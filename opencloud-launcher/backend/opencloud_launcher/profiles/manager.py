from pathlib import Path
import json


class ProfileManager:
    def __init__(self, file_path: Path):
        self.file_path = file_path
        if not self.file_path.exists():
            self.file_path.write_text("[]", encoding="utf-8")

    def list_profiles(self) -> list[dict]:
        return json.loads(self.file_path.read_text(encoding="utf-8"))

    def add_profile(self, profile: dict) -> None:
        profiles = self.list_profiles()
        profiles.append(profile)
        self.file_path.write_text(json.dumps(profiles, indent=2), encoding="utf-8")
