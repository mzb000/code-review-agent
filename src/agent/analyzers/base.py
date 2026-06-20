from abc import ABC, abstractmethod
from typing import List
from ..core.context import ReviewContext


class BaseAnalyzer(ABC):
    def __init__(self):
        self.name = self.__class__.__name__

    @abstractmethod
    async def analyze(self, context: ReviewContext) -> dict:
        pass

    @abstractmethod
    def supports_language(self, language: str) -> bool:
        pass

    def get_supported_languages(self) -> List[str]:
        return []
