"""Détecteurs de stack technique fournis par défaut avec GSE Guardian.

Chaque détecteur est indépendant et implémente `guardian.core.detector.Detector`.
Pour ajouter un nouveau détecteur : créer un module dans ce dossier, implémenter
la classe, puis l'ajouter à `ALL_DETECTORS` ci-dessous.
"""

from __future__ import annotations

from pathlib import Path

from guardian.core.detector import Detector
from guardian.core.models import DetectionReport
from guardian.detectors.django import DjangoDetector
from guardian.detectors.docker import DockerDetector
from guardian.detectors.docker_compose import DockerComposeDetector
from guardian.detectors.fastapi import FastApiDetector
from guardian.detectors.git import GitDetector
from guardian.detectors.github_actions import GitHubActionsDetector
from guardian.detectors.nextjs import NextJsDetector
from guardian.detectors.node import NodeDetector
from guardian.detectors.playwright import PlaywrightDetector
from guardian.detectors.postgresql import PostgreSqlDetector
from guardian.detectors.prisma import PrismaDetector
from guardian.detectors.python_stack import PythonDetector
from guardian.detectors.pytest_stack import PytestDetector
from guardian.detectors.react import ReactDetector
from guardian.detectors.typescript import TypeScriptDetector
from guardian.detectors.vitest import VitestDetector

ALL_DETECTORS: list[Detector] = [
    NodeDetector(),
    NextJsDetector(),
    ReactDetector(),
    TypeScriptDetector(),
    PythonDetector(),
    FastApiDetector(),
    DjangoDetector(),
    DockerDetector(),
    DockerComposeDetector(),
    PostgreSqlDetector(),
    PrismaDetector(),
    GitDetector(),
    GitHubActionsDetector(),
    PlaywrightDetector(),
    VitestDetector(),
    PytestDetector(),
]


def detect_stack(project_path: Path) -> DetectionReport:
    """Exécute tous les détecteurs enregistrés sur `project_path`."""
    detections = [detector.detect(project_path) for detector in ALL_DETECTORS]
    return DetectionReport(project_path=str(project_path), detections=detections)
