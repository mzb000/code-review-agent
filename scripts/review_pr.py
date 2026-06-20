#!/usr/bin/env python3
"""Review all files in a pull request using the AI Code Review Agent."""

import os
import sys
import subprocess
from pathlib import Path


def get_pr_changed_files(base_branch: str = "main") -> list:
    result = subprocess.run(
        ["git", "diff", "--name-only", f"origin/{base_branch}..."],
        capture_output=True, text=True, check=True
    )
    return [f for f in result.stdout.strip().split("\n") if f]


def main():
    base = sys.argv[1] if len(sys.argv) > 1 else "main"
    files = get_pr_changed_files(base)

    if not files:
        print("No changed files found.")
        return

    for file_path in files:
        path = Path(file_path)
        if path.suffix in (".py", ".js", ".ts", ".java", ".go", ".rs"):
            print(f"\n{'='*60}")
            print(f"Reviewing: {file_path}")
            print(f"{'='*60}")
            subprocess.run(["ai-code-review", "review", str(path)])


if __name__ == "__main__":
    main()
