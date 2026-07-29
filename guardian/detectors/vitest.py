"""Détecteur Vitest."""

from __future__ import annotations

from pathlib import Path

from guardian.core.detector import Detector
from guardian.core.models import Confidence, Detection
from guardian.detectors.utils import find_first_glob, has_package_json_dependency


class VitestDetector(Detector):
    technology = "Vitest"

    def detect(self, project_path: Path) -> Detection:
        evidence: list[str] = []

        dependency = has_package_json_dependency(project_path, "vitest")
        if dependency:
            evidence.append(dependency)

        config = find_first_glob(project_path, "vitest.config.*")
        if config:
            evidence.append(f"{config.name} présent")

        if evidence:
            return Detection(
                technology=self.technology,
                detected=True,
                evidence=evidence,
                confidence=Confidence.HIGH,
            )
        return Detection(technology=self.technology, detected=False)
