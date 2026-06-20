from typing import Optional


class AnthropicProvider:
    def __init__(self, api_key: str, model: str = "claude-3-opus-20240229", **kwargs):
        self.api_key = api_key
        self.model = model
        self.kwargs = kwargs

    async def review(self, system_prompt: str, user_prompt: str) -> dict:
        from anthropic import AsyncAnthropic
        client = AsyncAnthropic(api_key=self.api_key)
        response = await client.messages.create(
            model=self.model,
            system=system_prompt,
            messages=[{"role": "user", "content": user_prompt}],
            **self.kwargs
        )
        return {
            "provider": "anthropic",
            "model": self.model,
            "content": response.content[0].text,
            "usage": response.usage.model_dump() if response.usage else {},
        }
