import pytest
from datetime import datetime
from src.agent.core.context import ReviewContext, ReviewIssue


def test_review_context_creation():
    context = ReviewContext()
    assert context.language == "unknown"
    assert context.code == ""
    assert len(context.issues) == 0
    assert isinstance(context.timestamp, datetime)


def test_add_issue():
    context = ReviewContext()
    issue = ReviewIssue(
        line=10,
        column=5,
        severity="high",
        message="Test issue",
        rule_id="TEST-001",
    )
    context.add_issue(issue)
    assert len(context.issues) == 1
    assert context.issues[0].rule_id == "TEST-001"


def test_add_metric():
    context = ReviewContext()
    context.add_metric("lines", 100)
    assert context.metrics["lines"] == 100


def test_reset():
    context = ReviewContext(code="test", language="python")
    context.add_metric("lines", 50)
    context.reset()

    assert context.code == ""
    assert context.language == "unknown"
    assert len(context.metrics) == 0
    assert len(context.issues) == 0
