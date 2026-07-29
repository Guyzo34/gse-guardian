"""Détecteur Docker Compose."""

from __future__ import annotations

from pathlib import Path

from guardian.core.detector import Detector
from guardian.core.models import Confidence, Detection

COMPOSE_FILENAMES = (
    "docker-compose.yml",
    "docker-compose.yaml",
    "compose.yml",
    "compose.yaml",
)


class DockerComposeDetector(Detector):
    technology = "Docker Compose"

    def detect(self, project_path: Path) -> Detection:
        for filename in COMPOSE_FILENAMES:
            if (project_path / filename).is_file():
                return Detection(
                    technology=self.technology,
                    detected=True,
                    evidence=[f"{filename} présent"],
                    confidence=Confidence.HIGH,
                )
        return Detection(technology=self.technology, detected=False)
