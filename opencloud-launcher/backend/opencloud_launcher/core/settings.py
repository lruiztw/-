from pathlib import Path
from pydantic import BaseModel
import json


class LauncherSettings(BaseModel):
    github_repo: str = "OpenCloudTeam/opencloud-mc-pack"
    update_channel: str = "stable"
    instance_id: str = "default"
    ram_mb: int = 4096
    java_path: str | None = None
    resolution: str = "1280x720"
    language: str = "es-ES"


class SettingsService:
    def __init__(self, file_path: Path) -> None:
        self.file_path = file_path
        self.current = self._load_or_default()

    def _load_or_default(self) -> LauncherSettings:
        if not self.file_path.exists():
            settings = LauncherSettings()
            self.save(settings)
            return settings

        return LauncherSettings.model_validate_json(self.file_path.read_text(encoding="utf-8"))

    def save(self, settings: LauncherSettings) -> None:
        self.file_path.write_text(
            json.dumps(settings.model_dump(), indent=2, ensure_ascii=False),
            encoding="utf-8",
        )
        self.current = settings
