from dataclasses import dataclass


@dataclass
class Session:
    username: str
    access_token: str | None
    is_premium: bool


class AuthService:
    def __init__(self, token_file):
        self.token_file = token_file

    def login_offline(self, nickname: str) -> Session:
        return Session(username=nickname, access_token=None, is_premium=False)

    def login_microsoft_device_code(self) -> Session:
        # Base conceptual: integrar MSAL + Xbox Live + XSTS + Minecraft profile.
        return Session(username="premium_user", access_token="token_stub", is_premium=True)
