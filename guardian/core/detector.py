"""Interface de base pour les détecteurs de stack technique GSE Guardian.

Un détecteur vérifie, en lecture seule et sans exécuter aucune commande, la
présence d'une technologie précise dans un projet local, et retourne une
`Detection` accompagnée de ses preuves. Les détecteurs concrets fournis par
défaut vivent dans `guardian.detectors` ; chacun est indépendant des autres.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

from guardian.core.models import Detection


class Detector(ABC):
    """Classe de base à implémenter par tout détecteur de stack technique."""

    technology: str

    @abstractmethod
    def detect(self, project_path: Path) -> Detection:
        """Analyse `project_path` (lecture seule) et retourne le résultat."""
        raise NotImplementedError
