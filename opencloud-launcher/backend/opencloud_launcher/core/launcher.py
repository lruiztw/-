from pathlib import Path

from opencloud_launcher.auth.service import AuthService
from opencloud_launcher.core.settings import SettingsService
from opencloud_launcher.github.client import GitHubModpackClient
from opencloud_launcher.java.manager import JavaManager
from opencloud_launcher.profiles.manager import ProfileManager
from opencloud_launcher.updater.service import UpdateService


class LauncherApp:
    def __init__(self) -> None:
        self.base_dir = Path.home() / ".opencloud-launcher"
        self.base_dir.mkdir(parents=True, exist_ok=True)

        self.settings = SettingsService(self.base_dir / "settings.json")
        self.auth = AuthService(self.base_dir / "tokens.json")
        self.profiles = ProfileManager(self.base_dir / "profiles.json")
        self.github = GitHubModpackClient(self.settings.current.github_repo)
        self.updater = UpdateService(
            game_dir=self.base_dir / "instances" / self.settings.current.instance_id,
            github_client=self.github,
            channel=self.settings.current.update_channel,
        )
        self.java = JavaManager()

    def run(self) -> None:
        java_info = self.java.ensure_java([17, 21])
        print(f"Java detectado: {java_info}")

        remote_manifest = self.updater.fetch_remote_manifest()
        plan = self.updater.build_delta_plan(remote_manifest)
        self.updater.apply_plan(plan)

        print("Launcher inicializado. Integrar aquí la UI principal y el arranque real de Minecraft.")
