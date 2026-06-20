import pytest
from typer.testing import CliRunner
from src.cli.main import cli

runner = CliRunner()


def test_cli_help():
    result = runner.invoke(cli, ["--help"])
    assert result.exit_code == 0
    assert "AI Code Review Agent" in result.output


def test_cli_version():
    result = runner.invoke(cli, ["version"])
    assert result.exit_code == 0
    assert "v1.0.0" in result.output


def test_cli_review_nonexistent():
    result = runner.invoke(cli, ["review", "nonexistent_file.py"])
    assert result.exit_code == 0
