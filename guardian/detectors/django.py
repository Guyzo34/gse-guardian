"""Détecteur Django."""

from __future__ import annotations

from pathlib import Path

from guardian.core.detector import Detector
from guardian.core.models import Confidence, Detection
from guardian.detectors.utils import python_dependency_evidence


class DjangoDetector(Detector):
    technology = "Django"

    def detect(self, project_path: Path) -> Detection:
        evidence = python_dependency_evidence(project_path, "django")

        if (project_path / "manage.py").is_file():
            evidence.append("manage.py présent")

        if evidence:
            return Detection(
                technology=self.technology,
                detected=True,
                evidence=evidence,
                confidence=Confidence.HIGH,
            )
        return Detection(technology=self.technology, detected=False)
