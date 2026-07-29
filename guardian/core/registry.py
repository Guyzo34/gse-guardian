"""Registre central des plugins et règles disponibles.

Ce module ne fait qu'enregistrer et exposer des instances ; il ne contient
aucune logique d'audit. Le chargement effectif des plugins/règles (découverte
sur disque, entry points...) sera ajouté lors d'une mission ultérieure.
"""

from __future__ import annotations

from guardian.core.plugin import Plugin
from guardian.core.rule import Rule


class Registry:
    """Registre en mémoire des plugins et règles enregistrés."""

    def __init__(self) -> None:
        self._plugins: dict[str, Plugin] = {}
        self._rules: dict[str, Rule] = {}

    def register_plugin(self, plugin: Plugin) -> None:
        self._plugins[plugin.metadata.name] = plugin
        for rule in plugin.rules():
            self.register_rule(rule)

    def register_rule(self, rule: Rule) -> None:
        self._rules[rule.metadata.id] = rule

    def get_plugin(self, name: str) -> Plugin | None:
        return self._plugins.get(name)

    def get_rule(self, rule_id: str) -> Rule | None:
        return self._rules.get(rule_id)

    def list_plugins(self) -> list[Plugin]:
        return list(self._plugins.values())

    def list_rules(self) -> list[Rule]:
        return list(self._rules.values())


registry = Registry()
