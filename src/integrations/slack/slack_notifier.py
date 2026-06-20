from typing import Optional


class SlackNotifier:
    def __init__(self, webhook_url: Optional[str] = None, bot_token: Optional[str] = None):
        self.webhook_url = webhook_url
        self.bot_token = bot_token

    async def send_review_summary(self, summary: dict, channel: str = "#code-reviews") -> bool:
        return False
