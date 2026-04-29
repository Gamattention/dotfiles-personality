"""Compute a 4-letter 'dotfiles MBTI' from traits."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Tuple

from .rules.base import Trait


# 4 axes, each (positive_letter, negative_letter, positive_name, negative_name)
AXES: Dict[str, Tuple[str, str, str, str]] = {
    "V_T": ("V", "T", "Visual", "Terminal"),
    "E_M": ("E", "M", "Extensive", "Minimal"),
    "T_C": ("C", "R", "Cutting-edge", "tRaditional"),
    "P_R": ("P", "R", "Paranoid", "Relaxed"),
}


PERSONA_NAMES: Dict[str, str] = {
    # Terminal cluster
    "TMCP": "终端苦行僧",
    "TMCR": "极简黑客",
    "TMRP": "UNIX 遗老",
    "TMRR": "佛系命令行",
    "TECP": "终端发烧友",
    "TECR": "插件收集控",
    "TERP": "复古赛博僧",
    "TERR": "Vim 禅修者",
    # Visual cluster
    "VMCP": "VSCode 精算师",
    "VMCR": "GUI 极简主义",
    "VMRP": "IDE 老派",
    "VMRR": "现代佛系",
    "VECP": "配置狂热粉",
    "VECR": "主题切换专家",
    "VERP": "企业安全官",
    "VERR": "设定即艺术",
}


@dataclass
class Persona:
    code: str              # e.g. "TMCP"
    name: str              # e.g. "终端苦行僧"
    axis_scores: Dict[str, int]
    axis_explanations: Dict[str, str]


def compute_persona(traits: List[Trait]) -> Persona:
    scores = {k: 0 for k in AXES}
    for t in traits:
        for k, v in (t.axis_contrib or {}).items():
            if k in scores:
                scores[k] += int(v)

    code = ""
    expl: Dict[str, str] = {}
    for axis, (pos, neg, pos_name, neg_name) in AXES.items():
        val = scores[axis]
        if val >= 0:
            code += pos
            expl[axis] = f"{pos_name} (+{val})" if val > 0 else f"{pos_name} (0)"
        else:
            code += neg
            expl[axis] = f"{neg_name} ({val})"

    name = PERSONA_NAMES.get(code, "未分类怪咖")
    return Persona(code=code, name=name, axis_scores=scores, axis_explanations=expl)
