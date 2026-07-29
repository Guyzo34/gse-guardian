# GSE Guardian

Outil Open Source permettant d'auditer automatiquement une application avant
sa mise en production.

> Statut : socle technique uniquement. Aucune règle d'audit n'est encore
> implémentée.

## Stack

- Python 3.14
- [uv](https://docs.astral.sh/uv/) pour la gestion du projet et des dépendances
- [Typer](https://typer.tiangolo.com/) pour le CLI
- [Rich](https://rich.readthedocs.io/) pour l'affichage terminal
- [Pydantic](https://docs.pydantic.dev/) pour les modèles de données
- [Pytest](https://docs.pytest.org/) pour les tests

## Installation

```bash
uv sync
```

## Utilisation

```bash
uv run gse detect
uv run gse audit
uv run gse doctor
uv run gse version
```

Chaque commande est un stub qui affiche `Not implemented` : le CLI est en
place, aucune logique d'audit n'a encore été développée.

## Architecture

```
gse-guardian/
├── guardian/         # coeur applicatif : CLI + contrats (Plugin, Rule, Registry)
│   ├── cli.py
│   └── core/
│       ├── models.py     # modèles Pydantic (Severity, AuditResult, métadonnées)
│       ├── plugin.py      # interface de base des plugins
│       ├── rule.py        # interface de base des règles d'audit
│       └── registry.py    # registre des plugins/règles enregistrés
├── plugins/          # implémentations concrètes de plugins (par écosystème)
├── rules/            # implémentations concrètes de règles d'audit
├── tests/            # tests unitaires (pytest)
└── pyproject.toml
```

### Ajouter un plugin

Créer un sous-module dans `plugins/` qui implémente `guardian.core.plugin.Plugin`
et l'enregistrer auprès de `guardian.core.registry.registry`.

### Ajouter une règle d'audit

Créer un sous-module dans `rules/` qui implémente `guardian.core.rule.Rule`
(ou la fournir via un plugin) et l'enregistrer auprès du registre.

## Tests

```bash
uv run pytest
```
