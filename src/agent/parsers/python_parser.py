import ast
from typing import Any, Dict, List, Optional
from .base import BaseParser, ASTNode


class PythonParser(BaseParser):
    def parse(self, code: str) -> Optional[ASTNode]:
        try:
            tree = ast.parse(code)
            return self._build_node(tree, 1, len(code.split("\n")))
        except SyntaxError:
            return None

    def _build_node(self, node: ast.AST, start: int, end: int) -> ASTNode:
        return ASTNode(
            node_type=type(node).__name__,
            start_line=getattr(node, "lineno", start),
            end_line=getattr(node, "end_lineno", end),
        )

    def get_functions(self, node: ASTNode) -> List[Dict[str, Any]]:
        return []

    def get_classes(self, node: ASTNode) -> List[Dict[str, Any]]:
        return []

    def get_imports(self, node: ASTNode) -> List[Dict[str, Any]]:
        return []
