import re
from pathlib import Path
from typing import List, Optional


class FileHelper:
    @staticmethod
    def read_file(path: Path) -> str:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()

    @staticmethod
    def write_file(path: Path, content: str) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)

    @staticmethod
    def get_files(directory: Path, pattern: str = "**/*") -> List[Path]:
        return [f for f in directory.glob(pattern) if f.is_file()]

    @staticmethod
    def get_file_size(path: Path) -> int:
        return path.stat().st_size

    @staticmethod
    def get_line_count(path: Path) -> int:
        with open(path, "r", encoding="utf-8") as f:
            return sum(1 for _ in f)


class StringHelper:
    @staticmethod
    def truncate(text: str, max_length: int = 100, suffix: str = "...") -> str:
        if len(text) <= max_length:
            return text
        return text[: max_length - len(suffix)] + suffix

    @staticmethod
    def to_snake_case(text: str) -> str:
        return re.sub(r"(?<!^)(?=[A-Z])", "_", text).lower().replace("-", "_")

    @staticmethod
    def extract_code_blocks(text: str) -> List[str]:
        return re.findall(r"```(?:\w+)?\n(.*?)```", text, re.DOTALL)
