"""Tests de la commande `gse detect`."""

from __future__ import annotations

import json
from pathlib import Path

from typer.testing import CliRunner

from guardian.cli import app

runner = CliRunner()


def _write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def test_detect_nextjs_typescript_prisma(tmp_path: Path) -> None:
    _write(
        tmp_path / "package.json",
        json.dumps(
            {
                "name": "demo",
                "dependencies": {"next": "^15.0.0", "react": "^19.0.0"},
                "devDependencies": {},
            }
        ),
    )
    _write(tmp_path / "tsconfig.json", "{}")
    _write(tmp_path / "prisma" / "schema.prisma", "datasource db {}\n")

    result = runner.invoke(app, ["detect", str(tmp_path), "--json"])

    assert result.exit_code == 0
    payload = json.loads(result.stdout)
    detections = {d["technology"]: d for d in payload["detections"]}

    assert detections["Node.js"]["detected"] is True
    assert detections["Next.js"]["detected"] is True
    assert detections["React"]["detected"] is True
    assert detections["TypeScript"]["detected"] is True
    assert detections["Prisma"]["detected"] is True
    assert detections["Prisma"]["evidence"]

    assert detections["Django"]["detected"] is False
    assert detections["FastAPI"]["detected"] is False


def test_detect_fastapi_postgresql_docker_compose(tmp_path: Path) -> None:
    _write(
        tmp_path / "pyproject.toml",
        """
[project]
name = "demo"
dependencies = ["fastapi>=0.115", "psycopg2-binary>=2.9"]
""",
    )
    _write(
        tmp_path / "docker-compose.yml",
        """
services:
  db:
    image: postgres:16
""",
    )

    result = runner.invoke(app, ["detect", str(tmp_path), "--json"])

    assert result.exit_code == 0
    payload = json.loads(result.stdout)
    detections = {d["technology"]: d for d in payload["detections"]}

    assert detections["FastAPI"]["detected"] is True
    assert detections["Docker Compose"]["detected"] is True
    assert detections["PostgreSQL"]["detected"] is True
    assert detections["PostgreSQL"]["confidence"] == "high"
    assert detections["Python"]["detected"] is True

    assert detections["Next.js"]["detected"] is False
    assert detections["Docker"]["detected"] is False


def test_detect_empty_directory(tmp_path: Path) -> None:
    result = runner.invoke(app, ["detect", str(tmp_path), "--json"])

    assert result.exit_code == 0
    payload = json.loads(result.stdout)
    assert payload["detections"]
    assert all(not d["detected"] for d in payload["detections"])
    assert all(d["evidence"] == [] for d in payload["detections"])
    assert all(d["confidence"] is None for d in payload["detections"])


def test_detect_missing_path(tmp_path: Path) -> None:
    missing = tmp_path / "does-not-exist"

    result = runner.invoke(app, ["detect", str(missing)])

    assert result.exit_code != 0
    assert "n'existe pas" in result.output


def test_detect_json_output_is_valid(tmp_path: Path) -> None:
    _write(tmp_path / "package.json", json.dumps({"dependencies": {}}))

    result = runner.invoke(app, ["detect", str(tmp_path), "--json"])

    assert result.exit_code == 0
    payload = json.loads(result.stdout)

    assert payload["project_path"] == str(tmp_path.resolve())
    assert isinstance(payload["detections"], list)
    for detection in payload["detections"]:
        assert {"technology", "detected", "evidence", "confidence"}.issubset(detection.keys())


def test_detect_plain_output_lists_not_detected(tmp_path: Path) -> None:
    _write(tmp_path / "package.json", json.dumps({"dependencies": {"react": "^19.0.0"}}))

    result = runner.invoke(app, ["detect", str(tmp_path)])

    assert result.exit_code == 0
    assert str(tmp_path.resolve()) in result.output
    assert "Technologies non détectées" in result.output
