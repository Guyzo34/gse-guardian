"""Détecteur Pytest."""

from __future__ import annotations

from pathlib import Path

from guardian.core.detector import Detector
from guardian.core.models import Confidence, Detection
from guardian.detectors.utils import python_dependency_evidence


class PytestDetector(Detector):
    technology = "Pytest"

    def detect(self, project_path: Path) -> Detection:
        evidence = python_dependency_evidence(project_path, "pytest")

        tests_dir = project_path / "tests"
        if tests_dir.is_dir():
            test_files = sorted(tests_dir.rglob("test_*.py"))
            if test_files:
                sample = test_files[0].relative_to(project_path)
                evidence.append(f"fichiers test_*.py trouvés dans tests/ (ex. {sample})")

        if evidence:
            return Detection(
                technology=self.technology,
                detected=True,
                evidence=evidence,
                confidence=Confidence.HIGH,
            )
        return Detection(technology=self.technology, detected=False)
