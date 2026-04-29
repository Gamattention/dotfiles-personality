"""Rule framework: each rule inspects a ScanResult and yields Traits."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable, Iterable, List

from ..scanner import ScanResult


@dataclass
class Trait:
    """A single personality trait extracted from dotfiles."""

    id: str
    label: str                # short label for the card, e.g. "空间节俭派"
    blurb: str                # one-line humorous description
    axis_contrib: dict = field(default_factory=dict)  # e.g. {"V_T": +1, "E_M": -2}


RuleFn = Callable[[ScanResult], Iterable[Trait]]


_REGISTRY: List[RuleFn] = []


def rule(fn: RuleFn) -> RuleFn:
    """Decorator: register a rule function."""
    _REGISTRY.append(fn)
    return fn


def all_rules() -> List[RuleFn]:
    return list(_REGISTRY)


def evaluate(scan: ScanResult) -> List[Trait]:
    traits: List[Trait] = []
    for fn in _REGISTRY:
        try:
            for t in fn(scan) or []:
                traits.append(t)
        except Exception:  # noqa: BLE001 - rules must never crash the run
            continue
    return traits
