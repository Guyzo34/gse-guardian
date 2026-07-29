"""Détecteur Prisma."""

from __future__ import annotations

from pathlib import Path

from guardian.core.detector import Detector
from guardian.core.models import Confidence, Detection
from guardian.detectors.utils import has_package_json_dependency


class PrismaDetector(Detector):
    technology = "Prisma"

    def detect(self, project_path: Path) -> Detection:
        evidence: list[str] = []

        if (project_path / "prisma").is_dir():
            evidence.append("dossier prisma présent")

        dependency = has_package_json_dependency(project_path, "@prisma/client")
        if dependency:
            evidence.append(dependency)

        if evidence:
            return Detection(
                technology=self.technology,
                detected=True,
                evidence=evidence,
                confidence=Confidence.HIGH,
            )
        return Detection(technology=self.technology, detected=False)
