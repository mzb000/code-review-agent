import subprocess
from pathlib import Path
from typing import List, Optional


class GitClient:
    def __init__(self, repo_path: Optional[Path] = None):
        self.repo_path = repo_path or Path.cwd()

    def _run(self, *args: str) -> str:
        result = subprocess.run(
            ["git", "-C", str(self.repo_path), *args],
            capture_output=True, text=True, check=True
        )
        return result.stdout.strip()

    def get_diff(self, base: str = "main", head: Optional[str] = None) -> str:
        if head:
            return self._run("diff", f"{base}...{head}")
        return self._run("diff", base)

    def get_staged_files(self) -> List[str]:
        output = self._run("diff", "--cached", "--name-only")
        return [f for f in output.split("\n") if f]

    def get_changed_files(self) -> List[str]:
        output = self._run("diff", "--name-only")
        return [f for f in output.split("\n") if f]

    def get_current_branch(self) -> str:
        return self._run("rev-parse", "--abbrev-ref", "HEAD")

    def get_commit_hash(self, short: bool = True) -> str:
        args = ["rev-parse", "HEAD"]
        if short:
            args.insert(1, "--short")
        return self._run(*args)

    def get_author(self) -> str:
        return self._run("log", "-1", "--format=%an <%ae>")

    def get_file_content_at_commit(self, file_path: str, commit: str = "HEAD") -> str:
        return self._run("show", f"{commit}:{file_path}")
