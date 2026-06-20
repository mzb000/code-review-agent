from typing import Optional


class OpenAIProvider:
    def __init__(self, api_key: str, model: str = "gpt-4", **kwargs):
        self.api_key = api_key
        self.model = model
        self.kwargs = kwargs

    async def review(self, system_prompt: str, user_prompt: str) -> dict:
        from openai import AsyncOpenAI
        client = AsyncOpenAI(api_key=self.api_key)
        response = await client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            **self.kwargs
        )
        return {
            "provider": "openai",
            "model": self.model,
            "content": response.choices[0].message.content,
            "usage": response.usage.model_dump() if response.usage else {},
        }
