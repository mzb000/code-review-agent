from typing import Optional


class GitHubClient:
    def __init__(self, token: Optional[str] = None, repo: Optional[str] = None):
        self.token = token
        self.repo = repo

    async def create_review_comment(self, pr_number: int, body: str,
                                    commit_id: str, path: str, line: int) -> dict:
        return {"status": "pending", "message": "GitHub integration requires authentication"}

    async def get_pr_files(self, pr_number: int) -> list:
        return []

    async def post_review(self, pr_number: int, body: str, event: str = "COMMENT") -> dict:
        return {"status": "pending"}
