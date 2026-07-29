"""Interface de base pour les plugins GSE Guardian.

Un plugin regroupe un ensemble de règles d'audit (voir `guardian.core.rule.Rule`)
pour un écosystème donné (ex. Next.js, Django, Docker...). Les plugins concrets
vivent dans le dossier `plugins/` et s'enregistrent via `guardian.core.registry`.
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from guardian.core.models import PluginMetadata
from guardian.core.rule import Rule


class Plugin(ABC):
    """Classe de base à implémenter par tout plugin GSE Guardian."""

    @property
    @abstractmethod
    def metadata(self) -> PluginMetadata:
        """Métadonnées identifiant le plugin."""
        raise NotImplementedError

    @abstractmethod
    def rules(self) -> list[Rule]:
        """Liste des règles d'audit fournies par ce plugin."""
        raise NotImplementedError
