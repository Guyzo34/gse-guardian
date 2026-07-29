"""Détecteur FastAPI."""

from __future__ import annotations

from pathlib import Path

from guardian.core.detector import Detector
from guardian.core.models import Confidence, Detection
from guardian.detectors.utils import python_dependency_evidence


class FastApiDetector(Detector):
    technology = "FastAPI"

    def detect(self, project_path: Path) -> Detection:
        evidence = python_dependency_evidence(project_path, "fastapi")
        if evidence:
            return Detection(
                technology=self.technology,
                detected=True,
                evidence=evidence,
                confidence=Confidence.HIGH,
            )
        return Detection(technology=self.technology, detected=False)
