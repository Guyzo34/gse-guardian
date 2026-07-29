"""Détecteur React."""

from __future__ import annotations

from pathlib import Path

from guardian.core.detector import Detector
from guardian.core.models import Confidence, Detection
from guardian.detectors.utils import has_package_json_dependency


class ReactDetector(Detector):
    technology = "React"

    def detect(self, project_path: Path) -> Detection:
        dependency = has_package_json_dependency(project_path, "react")
        if dependency:
            return Detection(
                technology=self.technology,
                detected=True,
                evidence=[dependency],
                confidence=Confidence.HIGH,
            )
        return Detection(technology=self.technology, detected=False)
