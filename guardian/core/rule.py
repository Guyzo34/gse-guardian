"""Interface de base pour les règles d'audit GSE Guardian.

Une règle vérifie une condition précise (sécurité, configuration, qualité...)
sur une application cible et produit un `AuditResult`. Les règles concrètes
vivent dans le dossier `rules/` ou sont fournies par des plugins.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

from guardian.core.models import AuditResult, RuleMetadata


class Rule(ABC):
    """Classe de base à implémenter par toute règle d'audit."""

    @property
    @abstractmethod
    def metadata(self) -> RuleMetadata:
        """Métadonnées identifiant la règle."""
        raise NotImplementedError

    @abstractmethod
    def check(self, target: Path) -> AuditResult:
        """Exécute la règle sur le projet cible et retourne son résultat."""
        raise NotImplementedError
