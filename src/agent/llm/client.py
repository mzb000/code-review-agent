import os
from typing import Optional
from ..core.config import LLMConfig
from ..core.context import ReviewContext
from .prompts import REVIEW_SYSTEM_PROMPT, REVIEW_USER_PROMPT


class LLMClient:
    def __init__(self, config: LLMConfig):
        self.config = config
        self._client = None

    async def initialize(self):
        api_key = self.config.api_key or os.environ.get("GEMINI_API_KEY") or os.environ.get("OPENAI_API_KEY")

        if self.config.provider == "google":
            from google import genai
            self._client = genai.Client(api_key=api_key)
        elif self.config.provider == "openai":
            from openai import AsyncOpenAI
            self._client = AsyncOpenAI(api_key=api_key)
        elif self.config.provider == "anthropic":
            from anthropic import AsyncAnthropic
            self._client = AsyncAnthropic(api_key=api_key)
        else:
            raise ValueError(f"Unsupported LLM provider: {self.config.provider}")

    async def review(self, context: ReviewContext) -> dict:
        if not self._client:
            await self.initialize()

        user_prompt = REVIEW_USER_PROMPT.format(
            language=context.language,
            code=context.code,
            file_path=context.file_path or "unknown"
        )

        if self.config.provider == "google":
            response = self._client.models.generate_content(
                model=self.config.model,
                contents=f"{REVIEW_SYSTEM_PROMPT}\n\n{user_prompt}",
            )
            return {
                "provider": "google",
                "model": self.config.model,
                "review": response.text,
                "usage": {},
            }
        elif self.config.provider == "openai":
            messages = [
                {"role": "system", "content": REVIEW_SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt},
            ]
            response = await self._client.chat.completions.create(
                model=self.config.model,
                messages=messages,
                temperature=self.config.temperature,
                max_tokens=self.config.max_tokens,
            )
            return {
                "provider": "openai",
                "model": self.config.model,
                "review": response.choices[0].message.content,
                "usage": response.usage.model_dump() if response.usage else {},
            }
        else:
            return {"provider": self.config.provider, "review": "LLM review pending implementation", "usage": {}}

    async def suggest_fix(self, code: str, issue: str) -> Optional[str]:
        if not self._client:
            await self.initialize()
        return None
