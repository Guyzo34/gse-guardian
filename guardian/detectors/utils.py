"""Fonctions utilitaires de lecture seule partagées par les détecteurs.

Toutes les fonctions de ce module se contentent de lire des fichiers déjà
présents sur disque : aucune écriture, aucune commande, aucun accès réseau.
"""

from __future__ import annotations

import json
import re
import tomllib
from pathlib import Path

_PEP508_NAME = re.compile(r"^[A-Za-z0-9_.-]+")


def read_text(path: Path) -> str | None:
    """Lit un fichier texte s'il existe, sinon retourne None."""
    if not path.is_file():
        return None
    try:
        return path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return None


def read_json(path: Path) -> dict | None:
    """Lit et parse un fichier JSON s'il existe et est valide."""
    text = read_text(path)
    if text is None:
        return None
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return None


def read_toml(path: Path) -> dict | None:
    """Lit et parse un fichier TOML s'il existe et est valide."""
    if not path.is_file():
        return None
    try:
        with path.open("rb") as handle:
            return tomllib.load(handle)
    except (OSError, tomllib.TOMLDecodeError):
        return None


def normalize_name(name: str) -> str:
    """Normalise un nom de package pour une comparaison insensible à la casse."""
    return re.sub(r"[-_.]+", "-", name).strip().lower()


def find_first_glob(project_path: Path, pattern: str) -> Path | None:
    """Retourne le premier fichier (ordre alphabétique) correspondant au motif."""
    matches = sorted(project_path.glob(pattern))
    return matches[0] if matches else None


def package_json_dependencies(project_path: Path) -> dict[str, str]:
    """Fusionne dependencies/devDependencies/peerDependencies de package.json."""
    data = read_json(project_path / "package.json")
    if not data:
        return {}
    deps: dict[str, str] = {}
    for key in ("dependencies", "devDependencies", "peerDependencies"):
        section = data.get(key)
        if isinstance(section, dict):
            deps.update(section)
    return deps


def has_package_json_dependency(project_path: Path, name: str) -> str | None:
    """Retourne une preuve textuelle si `name` est une dépendance npm déclarée."""
    target = normalize_name(name)
    for dep_name in package_json_dependencies(project_path):
        if normalize_name(dep_name) == target:
            return f'"{dep_name}" présent dans package.json'
    return None


def _pep508_names(entries: list) -> set[str]:
    names: set[str] = set()
    for entry in entries:
        if not isinstance(entry, str):
            continue
        match = _PEP508_NAME.match(entry.strip())
        if match:
            names.add(normalize_name(match.group(0)))
    return names


def _pyproject_dependency_names(project_path: Path) -> set[str]:
    data = read_toml(project_path / "pyproject.toml")
    if not data:
        return set()

    names: set[str] = set()

    project = data.get("project", {})
    if isinstance(project, dict):
        names |= _pep508_names(project.get("dependencies", []) or [])
        optional = project.get("optional-dependencies", {})
        if isinstance(optional, dict):
            for group in optional.values():
                if isinstance(group, list):
                    names |= _pep508_names(group)

    dep_groups = data.get("dependency-groups", {})
    if isinstance(dep_groups, dict):
        for group in dep_groups.values():
            if isinstance(group, list):
                names |= _pep508_names([entry for entry in group if isinstance(entry, str)])

    tool = data.get("tool", {})
    if isinstance(tool, dict):
        poetry = tool.get("poetry", {})
        if isinstance(poetry, dict):
            poetry_deps = poetry.get("dependencies", {})
            if isinstance(poetry_deps, dict):
                names |= {normalize_name(n) for n in poetry_deps if n.lower() != "python"}
            groups = poetry.get("group", {})
            if isinstance(groups, dict):
                for group in groups.values():
                    if isinstance(group, dict):
                        group_deps = group.get("dependencies", {})
                        if isinstance(group_deps, dict):
                            names |= {normalize_name(n) for n in group_deps}

    return names


def _requirements_dependency_names(project_path: Path) -> set[str]:
    text = read_text(project_path / "requirements.txt")
    if not text:
        return set()

    names: set[str] = set()
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or stripped.startswith("-"):
            continue
        match = _PEP508_NAME.match(stripped)
        if match:
            names.add(normalize_name(match.group(0)))
    return names


def python_dependency_evidence(project_path: Path, name: str) -> list[str]:
    """Retourne les preuves textuelles trouvées pour une dépendance Python."""
    target = normalize_name(name)
    evidence: list[str] = []
    if target in _pyproject_dependency_names(project_path):
        evidence.append(f'"{name}" présent dans pyproject.toml')
    if target in _requirements_dependency_names(project_path):
        evidence.append(f'"{name}" présent dans requirements.txt')
    return evidence
