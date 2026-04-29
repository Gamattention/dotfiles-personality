"""Rules over vimrc / neovim config."""
from __future__ import annotations

import re

from ..scanner import ScanResult
from .base import Trait, rule


def _vim_text(s: ScanResult) -> str:
    return s.text("vimrc") + "\n" + s.text("nvim")


@rule
def r_no_vim(s: ScanResult):
    if not s.any_of("vimrc", "nvim"):
        yield Trait(
            id="no_vim",
            label="不碰 Vim 的现代派",
            blurb="没有 vim 配置 — 你要么用 VSCode，要么是真·命令行极简主义。",
            axis_contrib={"V_T": +1, "T_C": +1},
        )


@rule
def r_neovim_user(s: ScanResult):
    if s.has("nvim"):
        yield Trait(
            id="neovim",
            label="Neovim 信徒",
            blurb="Lua 配置，plugin 一大串，你相信未来。",
            axis_contrib={"T_C": +2, "V_T": -1},
        )


@rule
def r_no_syntax_highlight(s: ScanResult):
    txt = _vim_text(s)
    if not txt.strip():
        return
    if re.search(r"syntax\s+on", txt) is None and re.search(r"syntax\s+enable", txt) is None:
        yield Trait(
            id="no_syntax",
            label="色盲派",
            blurb="vim 里没开 `syntax on`？你靠精神力读代码。",
            axis_contrib={"E_M": +1},
        )


@rule
def r_tab_width_2(s: ScanResult):
    txt = _vim_text(s)
    m = re.search(r"(?:set\s+)?tabstop\s*=\s*(\d+)", txt)
    if m:
        ts = int(m.group(1))
        if ts <= 2:
            yield Trait(
                id="tab2",
                label="空间节俭派",
                blurb=f"tabstop={ts}，像素都要省着用。",
                axis_contrib={"E_M": +1},
            )
        elif ts >= 8:
            yield Trait(
                id="tab8",
                label="古典缩进大师",
                blurb=f"tabstop={ts}，和 Linux kernel 肩并肩。",
                axis_contrib={"T_C": -1},
            )


@rule
def r_relative_number(s: ScanResult):
    txt = _vim_text(s)
    if re.search(r"relativenumber", txt):
        yield Trait(
            id="relnum",
            label="相对数派",
            blurb="行号相对论者 — 10j 一把梭。",
            axis_contrib={"E_M": -1},
        )


@rule
def r_plugin_manager(s: ScanResult):
    txt = _vim_text(s)
    if not txt:
        return
    for name, pat in [
        ("vim-plug", r"plug#begin|Plug\s+'"),
        ("Vundle", r"Vundle"),
        ("packer.nvim", r"packer\.startup"),
        ("lazy.nvim", r"require\(['\"]lazy['\"]"),
        ("Pathogen", r"pathogen#infect"),
    ]:
        if re.search(pat, txt):
            yield Trait(
                id=f"pm_{name}",
                label=f"{name} 玩家",
                blurb=f"用 {name} 管理插件，你的 vim 启动要 1 秒以上。",
                axis_contrib={"E_M": -1},
            )
            break


@rule
def r_leader_key(s: ScanResult):
    txt = _vim_text(s)
    m = re.search(r"mapleader\s*=\s*['\"](.)['\"]", txt)
    if m:
        leader = m.group(1)
        if leader == ",":
            yield Trait(id="leader_comma", label="逗号派", blurb="`<leader>` = 逗号，你是 2010 年代的人。", axis_contrib={"T_C": -1})
        elif leader == " ":
            yield Trait(id="leader_space", label="空格派", blurb="`<leader>` = 空格，现代 Vim 人。", axis_contrib={"T_C": +1})
