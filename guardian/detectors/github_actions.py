"""Détecteur GitHub Actions."""

from __future__ import annotations

from pathlib import Path

from guardian.core.detector import Detector
from guardian.core.models import Confidence, Detection


class GitHubActionsDetector(Detector):
    technology = "GitHub Actions"

    def detect(self, project_path: Path) -> Detection:
        if (project_path / ".github" / "workflows").is_dir():
            return Detection(
                technology=self.technology,
                detected=True,
                evidence=[".github/workflows présent"],
                confidence=Confidence.HIGH,
            )
        return Detection(technology=self.technology, detected=False)
