from typing import Optional


class GoogleProvider:
    def __init__(self, api_key: str, model: str = "gemini-pro", **kwargs):
        self.api_key = api_key
        self.model = model
        self.kwargs = kwargs

    async def review(self, system_prompt: str, user_prompt: str) -> dict:
        import google.generativeai as genai
        genai.configure(api_key=self.api_key)
        model = genai.GenerativeModel(self.model)
        response = model.generate_content(
            f"{system_prompt}\n\n{user_prompt}",
            **self.kwargs
        )
        return {
            "provider": "google",
            "model": self.model,
            "content": response.text,
            "usage": {},
        }
