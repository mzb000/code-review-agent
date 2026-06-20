from typing import Optional


class BitbucketClient:
    def __init__(self, username: Optional[str] = None, app_password: Optional[str] = None):
        self.username = username
        self.app_password = app_password

    async def create_pr_comment(self, repo_slug: str, pr_id: int, body: str) -> dict:
        return {"status": "pending", "message": "Bitbucket integration requires authentication"}
