"""Détecteur Node.js."""

from __future__ import annotations

from pathlib import Path

from guardian.core.detector import Detector
from guardian.core.models import Confidence, Detection


class NodeDetector(Detector):
    technology = "Node.js"

    def detect(self, project_path: Path) -> Detection:
        if (project_path / "package.json").is_file():
            return Detection(
                technology=self.technology,
                detected=True,
                evidence=["package.json présent"],
                confidence=Confidence.HIGH,
            )
        return Detection(technology=self.technology, detected=False)
