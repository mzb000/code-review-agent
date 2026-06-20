class VSCodeExtension:
    def __init__(self):
        self.name = "ai-code-review"
        self.display_name = "AI Code Review"
        self.version = "1.0.0"

    def get_commands(self) -> list:
        return [
            {"command": "aiCodeReview.reviewFile", "title": "Review Current File"},
            {"command": "aiCodeReview.reviewProject", "title": "Review Entire Project"},
            {"command": "aiCodeReview.fixIssue", "title": "Auto-Fix Issue"},
        ]

    def get_configuration(self) -> dict:
        return {
            "type": "object",
            "properties": {
                "aiCodeReview.enabled": {"type": "boolean", "default": True},
                "aiCodeReview.apiKey": {"type": "string"},
                "aiCodeReview.model": {"type": "string", "default": "gpt-4"},
            },
        }
