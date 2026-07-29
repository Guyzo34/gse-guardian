"""Détecteur Playwright."""

from __future__ import annotations

from pathlib import Path

from guardian.core.detector import Detector
from guardian.core.models import Confidence, Detection
from guardian.detectors.utils import find_first_glob, has_package_json_dependency


class PlaywrightDetector(Detector):
    technology = "Playwright"

    def detect(self, project_path: Path) -> Detection:
        evidence: list[str] = []

        dependency = has_package_json_dependency(project_path, "@playwright/test")
        if dependency:
            evidence.append(dependency)

        config = find_first_glob(project_path, "playwright.config.*")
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
