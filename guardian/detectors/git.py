"""Détecteur Git."""

from __future__ import annotations

from pathlib import Path

from guardian.core.detector import Detector
from guardian.core.models import Confidence, Detection


class GitDetector(Detector):
    technology = "Git"

    def detect(self, project_path: Path) -> Detection:
        if (project_path / ".git").exists():
            return Detection(
                technology=self.technology,
                detected=True,
                evidence=[".git présent"],
                confidence=Confidence.HIGH,
            )
        return Detection(technology=self.technology, detected=False)
