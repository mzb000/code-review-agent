from abc import ABC, abstractmethod
from typing import Any
from ..core.context import ReviewContext


class BaseReporter(ABC):
    def __init__(self, name: str):
        self.name = name

    @abstractmethod
    async def report(self, results: dict, context: ReviewContext) -> Any:
        pass
