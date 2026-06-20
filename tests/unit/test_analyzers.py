import pytest
from src.agent.analyzers import (
    CodeQualityAnalyzer,
    SecurityAnalyzer,
    PerformanceAnalyzer,
    StyleAnalyzer,
    BestPracticesAnalyzer,
    ComplexityAnalyzer,
    DependencyAnalyzer,
)
from src.agent.core.context import ReviewContext


@pytest.mark.asyncio
async def test_code_quality_analyzer(sample_python_code):
    analyzer = CodeQualityAnalyzer()
    context = ReviewContext(code=sample_python_code, language="python")
    result = await analyzer.analyze(context)

    assert "issues_count" in result
    assert "score" in result
    assert 0 <= result["score"] <= 100


@pytest.mark.asyncio
async def test_security_analyzer(sample_python_code):
    analyzer = SecurityAnalyzer()
    context = ReviewContext(code=sample_python_code, language="python")
    result = await analyzer.analyze(context)

    assert result["issues_count"] >= 1
    has_api_key_issue = any("API key" in i.message for i in result["issues"])
    assert has_api_key_issue


@pytest.mark.asyncio
async def test_performance_analyzer(sample_python_code):
    analyzer = PerformanceAnalyzer()
    context = ReviewContext(code=sample_python_code, language="python")
    result = await analyzer.analyze(context)

    assert "issues" in result


@pytest.mark.asyncio
async def test_style_analyzer(sample_python_code):
    analyzer = StyleAnalyzer()
    context = ReviewContext(code=sample_python_code, language="python")
    result = await analyzer.analyze(context)

    assert "issues" in result


@pytest.mark.asyncio
async def test_best_practices_analyzer(sample_python_code):
    analyzer = BestPracticesAnalyzer()
    context = ReviewContext(code=sample_python_code, language="python")
    result = await analyzer.analyze(context)

    assert "issues" in result


@pytest.mark.asyncio
async def test_complexity_analyzer(sample_python_code):
    analyzer = ComplexityAnalyzer()
    context = ReviewContext(code=sample_python_code, language="python")
    result = await analyzer.analyze(context)

    assert "metrics" in result
    assert result["metrics"]["total_lines"] > 0


@pytest.mark.asyncio
async def test_dependency_analyzer(sample_python_code):
    analyzer = DependencyAnalyzer()
    context = ReviewContext(code=sample_python_code, language="python")
    result = await analyzer.analyze(context)

    assert "imports" in result


@pytest.mark.asyncio
async def test_analyzer_language_support():
    security = SecurityAnalyzer()
    assert security.supports_language("python")
    assert security.supports_language("javascript")
    assert security.supports_language("unknown")

    performance = PerformanceAnalyzer()
    assert performance.supports_language("python")
    assert performance.supports_language("javascript")
    assert not performance.supports_language("unknown")
