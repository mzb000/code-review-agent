from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional
from pathlib import Path


class ASTNode:
    def __init__(self, node_type: str, start_line: int, end_line: int, **kwargs):
        self.node_type = node_type
        self.start_line = start_line
        self.end_line = end_line
        self.children: List[ASTNode] = []
        self.properties: Dict[str, Any] = kwargs


class BaseParser(ABC):
    @abstractmethod
    def parse(self, code: str) -> Optional[ASTNode]:
        pass

    @abstractmethod
    def get_functions(self, node: ASTNode) -> List[Dict[str, Any]]:
        pass

    @abstractmethod
    def get_classes(self, node: ASTNode) -> List[Dict[str, Any]]:
        pass

    @abstractmethod
    def get_imports(self, node: ASTNode) -> List[Dict[str, Any]]:
        pass
