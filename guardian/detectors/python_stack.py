"""Détecteur Python."""

from __future__ import annotations

from pathlib import Path

from guardian.core.detector import Detector
from guardian.core.models import Confidence, Detection


class PythonDetector(Detector):
    technology = "Python"

    def detect(self, project_path: Path) -> Detection:
        evidence: list[str] = []

        if (project_path / "pyproject.toml").is_file():
            evidence.append("pyproject.toml présent")
        if (project_path / "requirements.txt").is_file():
            evidence.append("requirements.txt présent")

        if evidence:
            return Detection(
                technology=self.technology,
                detected=True,
                evidence=evidence,
                confidence=Confidence.HIGH,
            )
        return Detection(technology=self.technology, detected=False)
