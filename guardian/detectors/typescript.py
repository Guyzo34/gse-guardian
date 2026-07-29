"""Détecteur TypeScript."""

from __future__ import annotations

from pathlib import Path

from guardian.core.detector import Detector
from guardian.core.models import Confidence, Detection


class TypeScriptDetector(Detector):
    technology = "TypeScript"

    def detect(self, project_path: Path) -> Detection:
        if (project_path / "tsconfig.json").is_file():
            return Detection(
                technology=self.technology,
                detected=True,
                evidence=["tsconfig.json présent"],
                confidence=Confidence.HIGH,
            )
        return Detection(technology=self.technology, detected=False)
