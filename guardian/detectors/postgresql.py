"""Détecteur PostgreSQL.

Preuves recherchées (en lecture seule, sans jamais afficher de secret) :
- mention "postgres" dans un fichier docker compose ;
- variable DATABASE_URL dans un fichier .env connu (le schéma est inspecté
  pour la confiance, jamais l'intégralité de la valeur n'est affichée) ;
- dépendance connue d'un client PostgreSQL (npm ou Python).
"""

from __future__ import annotations

from pathlib import Path

from guardian.core.detector import Detector
from guardian.core.models import Confidence, Detection
from guardian.detectors.docker_compose import COMPOSE_FILENAMES
from guardian.detectors.utils import (
    has_package_json_dependency,
    python_dependency_evidence,
    read_text,
)

ENV_FILENAMES = (
    ".env",
    ".env.local",
    ".env.development",
    ".env.production",
    ".env.test",
    ".env.example",
)

POSTGRES_DEPENDENCIES = ("pg", "postgres", "psycopg2", "psycopg2-binary", "psycopg", "asyncpg")
POSTGRES_URL_SCHEMES = ("postgres://", "postgresql://")


def _compose_evidence(project_path: Path) -> list[tuple[str, Confidence]]:
    found: list[tuple[str, Confidence]] = []
    for filename in COMPOSE_FILENAMES:
        text = read_text(project_path / filename)
        if text and "postgres" in text.lower():
            found.append((f'"postgres" trouvé dans {filename}', Confidence.HIGH))
    return found


def _database_url_evidence(project_path: Path) -> list[tuple[str, Confidence]]:
    found: list[tuple[str, Confidence]] = []
    for filename in ENV_FILENAMES:
        text = read_text(project_path / filename)
        if not text:
            continue
        for line in text.splitlines():
            stripped = line.strip()
            if not stripped or stripped.startswith("#") or "=" not in stripped:
                continue
            key, _, raw_value = stripped.partition("=")
            if key.strip().upper() != "DATABASE_URL":
                continue
            value = raw_value.strip().strip('"').strip("'")
            if value.lower().startswith(POSTGRES_URL_SCHEMES):
                found.append((f"DATABASE_URL (schéma PostgreSQL) trouvée dans {filename}", Confidence.HIGH))
            else:
                found.append((f"DATABASE_URL présente dans {filename}", Confidence.MEDIUM))
    return found


def _dependency_evidence(project_path: Path) -> list[tuple[str, Confidence]]:
    found: list[tuple[str, Confidence]] = []
    for name in POSTGRES_DEPENDENCIES:
        npm_evidence = has_package_json_dependency(project_path, name)
        if npm_evidence:
            found.append((npm_evidence, Confidence.HIGH))
        for py_evidence in python_dependency_evidence(project_path, name):
            found.append((py_evidence, Confidence.HIGH))
    return found


class PostgreSqlDetector(Detector):
    technology = "PostgreSQL"

    def detect(self, project_path: Path) -> Detection:
        found = [
            *_compose_evidence(project_path),
            *_database_url_evidence(project_path),
            *_dependency_evidence(project_path),
        ]

        if not found:
            return Detection(technology=self.technology, detected=False)

        evidence = [text for text, _ in found]
        confidence = Confidence.HIGH if any(c == Confidence.HIGH for _, c in found) else Confidence.MEDIUM
        return Detection(
            technology=self.technology,
            detected=True,
            evidence=evidence,
            confidence=confidence,
        )
