import pytest
from pathlib import Path
from src.agent.core import CodeReviewAgent, AgentConfig


@pytest.mark.asyncio
async def test_full_review_pipeline(tmp_path):
    test_file = tmp_path / "test_sample.py"
    test_file.write_text("""
import os

def process(data):
    API_KEY = "test-secret-12345"
    result = []
    for i in range(len(data)):
        result.append(data[i] * 2)
    return result

class Handler:
    def handle(self, event):
        try:
            print(f"Processing: {event}")
        except:
            pass
""")

    agent = CodeReviewAgent()
    result = await agent.review_file(test_file)

    assert "code_quality" in result
    assert "security" in result
    assert "style" in result
    assert "best_practices" in result
    assert "complexity" in result

    security_result = result["security"]
    assert security_result["issues_count"] >= 1


@pytest.mark.asyncio
async def test_directory_review(tmp_path):
    (tmp_path / "mod1.py").write_text("x = 1\n")
    (tmp_path / "mod2.py").write_text("y = 2\n")

    agent = CodeReviewAgent()
    results = await agent.review_directory(tmp_path, "*.py")

    assert len(results) == 2


def test_language_detection():
    agent = CodeReviewAgent()
    assert agent._detect_language(Path("test.py")) == "python"
    assert agent._detect_language(Path("test.js")) == "javascript"
    assert agent._detect_language(Path("test.tsx")) == "typescript"
    assert agent._detect_language(Path("test.java")) == "java"
    assert agent._detect_language(Path("test.unknown")) == "unknown"
