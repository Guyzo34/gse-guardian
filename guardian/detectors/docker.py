"""Détecteur Docker."""

from __future__ import annotations

from pathlib import Path

from guardian.core.detector import Detector
from guardian.core.models import Confidence, Detection


class DockerDetector(Detector):
    technology = "Docker"

    def detect(self, project_path: Path) -> Detection:
        if (project_path / "Dockerfile").is_file():
            return Detection(
                technology=self.technology,
                detected=True,
                evidence=["Dockerfile présent"],
                confidence=Confidence.HIGH,
            )
        return Detection(technology=self.technology, detected=False)
