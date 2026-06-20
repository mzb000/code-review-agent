from typing import Optional


class DiscordNotifier:
    def __init__(self, webhook_url: Optional[str] = None):
        self.webhook_url = webhook_url

    async def send_review_summary(self, summary: dict) -> bool:
        return False
