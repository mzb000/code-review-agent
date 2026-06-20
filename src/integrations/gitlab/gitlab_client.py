from typing import Optional


class GitLabClient:
    def __init__(self, token: Optional[str] = None, project_id: Optional[int] = None):
        self.token = token
        self.project_id = project_id

    async def create_mr_comment(self, mr_iid: int, body: str) -> dict:
        return {"status": "pending", "message": "GitLab integration requires authentication"}
