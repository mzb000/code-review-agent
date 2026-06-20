import asyncio
from typing import List, Optional
from pathlib import Path

from .config import AgentConfig
from .context import ReviewContext
from ..analyzers.base import BaseAnalyzer
from ..analyzers.code_quality import CodeQualityAnalyzer
from ..analyzers.security import SecurityAnalyzer
from ..analyzers.performance import PerformanceAnalyzer
from ..analyzers.style import StyleAnalyzer
from ..analyzers.best_practices import BestPracticesAnalyzer
from ..analyzers.complexity import ComplexityAnalyzer
from ..analyzers.dependencies import DependencyAnalyzer
from ..llm.client import LLMClient
from ..reporters.base import BaseReporter


class CodeReviewAgent:
    def __init__(self, config: Optional[AgentConfig] = None):
        self.config = config or AgentConfig()
        self.analyzers: List[BaseAnalyzer] = self._init_analyzers()
        self.llm_client = LLMClient(self.config.llm)
        self.reporters: List[BaseReporter] = []
        self.context = ReviewContext()

    def _init_analyzers(self) -> List[BaseAnalyzer]:
        return [
            CodeQualityAnalyzer(),
            SecurityAnalyzer(),
            PerformanceAnalyzer(),
            StyleAnalyzer(),
            BestPracticesAnalyzer(),
            ComplexityAnalyzer(),
            DependencyAnalyzer(),
        ]

    def register_reporter(self, reporter: BaseReporter) -> None:
        self.reporters.append(reporter)

    async def review_file(self, file_path: Path) -> dict:
        self.context.reset()
        self.context.file_path = file_path

        with open(file_path, "r", encoding="utf-8") as f:
            code = f.read()

        self.context.code = code
        self.context.language = self._detect_language(file_path)

        results = {}
        for analyzer in self.analyzers:
            if analyzer.supports_language(self.context.language):
                result = await analyzer.analyze(self.context)
                results[analyzer.name] = result

        ai_review = await self.llm_client.review(self.context)
        results["ai_review"] = ai_review

        for reporter in self.reporters:
            await reporter.report(results, self.context)

        return results

    async def review_directory(self, dir_path: Path, pattern: str = "**/*") -> dict:
        all_results = {}
        files = list(dir_path.glob(pattern))
        for file_path in files:
            if file_path.is_file() and self._is_supported(file_path):
                result = await self.review_file(file_path)
                all_results[str(file_path)] = result
        return all_results

    def _detect_language(self, file_path: Path) -> str:
        ext = file_path.suffix.lower()
        mapping = {
            ".py": "python",
            ".js": "javascript",
            ".ts": "typescript",
            ".tsx": "typescript",
            ".jsx": "javascript",
            ".java": "java",
            ".go": "go",
            ".rs": "rust",
            ".rb": "ruby",
            ".php": "php",
            ".cs": "csharp",
            ".cpp": "cpp",
            ".c": "c",
            ".h": "c",
            ".swift": "swift",
            ".kt": "kotlin",
            ".scala": "scala",
            ".sql": "sql",
            ".yaml": "yaml",
            ".yml": "yaml",
            ".json": "json",
            ".xml": "xml",
            ".md": "markdown",
            ".html": "html",
            ".css": "css",
            ".scss": "scss",
            ".sh": "shell",
            ".bat": "batch",
            ".ps1": "powershell",
        }
        return mapping.get(ext, "unknown")

    def _is_supported(self, file_path: Path) -> bool:
        return self._detect_language(file_path) != "unknown"
