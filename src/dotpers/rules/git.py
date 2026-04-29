"""Rules over .gitconfig."""
from __future__ import annotations

import re

from ..scanner import ScanResult
from .base import Trait, rule


@rule
def r_no_gitconfig(s: ScanResult):
    if not s.has("gitconfig"):
        yield Trait(id="no_gitconfig", label="新用户 / 临时工", blurb="没 .gitconfig — 要么刚装机，要么 GUI 党。", axis_contrib={"V_T": -1, "E_M": +1})


@rule
def r_gpg_sign(s: ScanResult):
    txt = s.text("gitconfig")
    if re.search(r"gpgsign\s*=\s*true", txt):
        yield Trait(id="gpg", label="偏执安全人格", blurb="每个 commit 都要 GPG 签名 — 你不信任任何人。", axis_contrib={"P_R": +2})


@rule
def r_editor_code(s: ScanResult):
    txt = s.text("gitconfig")
    m = re.search(r"editor\s*=\s*(\S+)", txt)
    if not m:
        return
    ed = m.group(1).lower()
    if "code" in ed:
        yield Trait(id="editor_vscode", label="VSCode 叛徒", blurb="git editor 设成 code — 你的心早已离开 vim。", axis_contrib={"V_T": -2})
    elif "nvim" in ed or ed == "vim":
        yield Trait(id="editor_vim", label="terminal 原教旨", blurb=f"git editor = {ed} — 提交信息都要在终端写完。", axis_contrib={"V_T": +2})
    elif "nano" in ed:
        yield Trait(id="editor_nano", label="Nano 坦白派", blurb="git editor = nano — 你不伪装，你就是想赶紧写完。", axis_contrib={"V_T": +1, "E_M": +2})


@rule
def r_pull_rebase(s: ScanResult):
    txt = s.text("gitconfig")
    if re.search(r"\[pull\][^\[]*rebase\s*=\s*true", txt, flags=re.DOTALL):
        yield Trait(id="pull_rebase", label="线性历史洁癖", blurb="pull.rebase = true — merge commits 让你反胃。", axis_contrib={"P_R": +1})


@rule
def r_aliases_git(s: ScanResult):
    txt = s.text("gitconfig")
    if "[alias]" in txt:
        count = len([l for l in txt.splitlines() if "=" in l and "[" not in l])
        if count >= 5:
            yield Trait(id="git_alias", label="git 快捷键大师", blurb=f"定义了 {count}+ 个 git alias — `git st` 是肌肉记忆。", axis_contrib={"E_M": -1})
