"""Rules over shell configs (zsh/bash/fish)."""
from __future__ import annotations

import re

from ..scanner import ScanResult
from .base import Trait, rule


def _shell_text(s: ScanResult) -> str:
    return "\n".join([s.text("zshrc"), s.text("bashrc"), s.text("fish")])


@rule
def r_zsh_user(s: ScanResult):
    if s.has("zshrc") and not s.has("fish"):
        yield Trait(id="zsh", label="Z shell 常住户", blurb="zsh + 一堆插件 = 开发者的默认生活。", axis_contrib={"T_C": +1})


@rule
def r_fish_user(s: ScanResult):
    if s.has("fish"):
        yield Trait(id="fish", label="Fish 逆潮派", blurb="Fish shell — 不兼容 POSIX，但你快乐。", axis_contrib={"T_C": +2, "E_M": +1})


@rule
def r_bash_only(s: ScanResult):
    if s.has("bashrc") and not s.has("zshrc") and not s.has("fish"):
        yield Trait(id="bash_only", label="Bash 守旧派", blurb="纯 bash 玩家 — 系统装啥用啥，你不折腾。", axis_contrib={"T_C": -2, "E_M": +2})


@rule
def r_oh_my_zsh(s: ScanResult):
    txt = s.text("zshrc")
    if "oh-my-zsh" in txt or "ohmyzsh" in txt:
        yield Trait(id="omz", label="Oh-My-Zsh 拥护者", blurb="framework 带你飞，plugin 管饱。", axis_contrib={"E_M": -1})


@rule
def r_starship_prompt(s: ScanResult):
    if s.has("starship") or "starship init" in _shell_text(s):
        yield Trait(id="starship", label="Starship 星舰指挥官", blurb="prompt 闪闪发光 — 你的终端比 IDE 好看。", axis_contrib={"V_T": -1, "T_C": +1})


@rule
def r_alias_count(s: ScanResult):
    txt = _shell_text(s)
    if not txt:
        return
    aliases = re.findall(r"^\s*alias\s+\w+", txt, flags=re.MULTILINE)
    n = len(aliases)
    if n >= 50:
        yield Trait(id="alias_many", label="别名上瘾者", blurb=f"你定义了 {n} 个 alias — RSI 预防专家。", axis_contrib={"E_M": -2})
    elif 15 <= n < 50:
        yield Trait(id="alias_some", label="按键节能派", blurb=f"{n} 个 alias，效率控的起点。", axis_contrib={"E_M": -1})
    elif n == 0 and (s.has("zshrc") or s.has("bashrc")):
        yield Trait(id="alias_zero", label="纯主义者", blurb="零 alias — 你不怕多敲几个字符。", axis_contrib={"E_M": +1})


@rule
def r_typo_aliases(s: ScanResult):
    txt = _shell_text(s)
    suspects = []
    for m in re.finditer(r"^\s*alias\s+(\w+)\s*=\s*['\"]?(\S+?)['\"]?\s*$", txt, flags=re.MULTILINE):
        name, expansion = m.group(1), m.group(2)
        # obvious typo aliases
        if name in {"gti", "gst", "gpl", "gpsh", "sl", "cdd", "mkae", "grpe"}:
            suspects.append(name)
    if suspects:
        yield Trait(
            id="typo_fix",
            label="手抖修复工程师",
            blurb=f"你为 `{', '.join(suspects[:3])}` 定义了别名 — 承认吧，你经常手抖。",
            axis_contrib={"E_M": -1},
        )


@rule
def r_vi_mode(s: ScanResult):
    txt = _shell_text(s)
    if re.search(r"bindkey\s+-v|set\s+-o\s+vi|fish_vi_key_bindings", txt):
        yield Trait(id="shell_vi_mode", label="shell 里也 vim", blurb="你的 shell 是 vim，vim 是 shell — 肌肉记忆专精。", axis_contrib={"V_T": +2})


@rule
def r_plugins_many(s: ScanResult):
    txt = s.text("zshrc")
    m = re.search(r"plugins\s*=\s*\(([^)]+)\)", txt, flags=re.DOTALL)
    if m:
        count = len(m.group(1).split())
        if count >= 10:
            yield Trait(id="plugins_many", label="插件收集控", blurb=f"zsh plugins={count} — 启动时间是你永恒的痛。", axis_contrib={"E_M": -2})
