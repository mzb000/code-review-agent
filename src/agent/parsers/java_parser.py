from typing import Any, Dict, List, Optional
from .base import BaseParser, ASTNode


class JavaParser(BaseParser):
    def parse(self, code: str) -> Optional[ASTNode]:
        return ASTNode("CompilationUnit", 1, len(code.split("\n")))

    def get_functions(self, node: ASTNode) -> List[Dict[str, Any]]:
        return []

    def get_classes(self, node: ASTNode) -> List[Dict[str, Any]]:
        return []

    def get_imports(self, node: ASTNode) -> List[Dict[str, Any]]:
        return []
