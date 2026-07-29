"""Tests du socle CLI : les commandes non encore implémentées répondent 'Not implemented'.

`detect` est désormais implémentée (voir tests/test_detect.py) et n'est donc
plus couverte par ce stub générique.
"""

from __future__ import annotations

import pytest
from typer.testing import CliRunner

from guardian.cli import app

runner = CliRunner()


@pytest.mark.parametrize("command", ["audit", "doctor", "version"])
def test_command_not_implemented(command: str) -> None:
    result = runner.invoke(app, [command])

    assert result.exit_code == 0
    assert "Not implemented" in result.stdout
