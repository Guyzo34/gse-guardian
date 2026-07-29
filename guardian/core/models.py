"""Modèles de données partagés (contrats), sans logique métier."""

from __future__ import annotations

from enum import Enum

from pydantic import BaseModel


class Severity(str, Enum):
    """Niveau de gravité d'un résultat d'audit."""

    INFO = "info"
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class PluginMetadata(BaseModel):
    """Métadonnées décrivant un plugin GSE Guardian."""

    name: str
    version: str
    description: str = ""


class RuleMetadata(BaseModel):
    """Métadonnées décrivant une règle d'audit."""

    id: str
    title: str
    description: str = ""
    severity: Severity = Severity.INFO


class AuditResult(BaseModel):
    """Résultat produit par l'exécution d'une règle d'audit."""

    rule_id: str
    passed: bool
    message: str = ""


class Confidence(str, Enum):
    """Niveau de confiance associé à une détection de technologie."""

    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


class Detection(BaseModel):
    """Résultat produit par un détecteur de stack technique."""

    technology: str
    detected: bool
    evidence: list[str] = []
    confidence: Confidence | None = None


class DetectionReport(BaseModel):
    """Rapport complet de détection de stack pour un projet."""

    project_path: str
    detections: list[Detection]
