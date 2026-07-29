"""Tests du socle CLI : chaque commande doit répondre 'Not implemented'."""

from __future__ import annotations

import pytest
from typer.testing import CliRunner

from guardian.cli import app

runner = CliRunner()


@pytest.mark.parametrize("command", ["detect", "audit", "doctor", "version"])
def test_command_not_implemented(command: str) -> None:
    result = runner.invoke(app, [command])

    assert result.exit_code == 0
    assert "Not implemented" in result.stdout
