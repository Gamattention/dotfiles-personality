"""Rules over tmux, ssh, editorconfig, terminal emulators."""
from __future__ import annotations

import re

from ..scanner import ScanResult
from .base import Trait, rule


@rule
def r_tmux(s: ScanResult):
    if not s.has("tmux"):
        return
    txt = s.text("tmux")
    if re.search(r"set(-option)?\s+-g\s+prefix\s+C-a", txt):
        yield Trait(id="tmux_prefix_a", label="GNU screen 遗老", blurb="tmux prefix 改回 C-a — 你的肌肉记忆来自 20 年前。", axis_contrib={"T_C": -1, "E_M": -1})
    else:
        yield Trait(id="tmux_user", label="多窗派", blurb="tmux 在手 — 一个终端搞定一切。", axis_contrib={"E_M": -1})


@rule
def r_editorconfig(s: ScanResult):
    if s.has("editorconfig"):
        yield Trait(id="editorconfig", label="团队协作楷模", blurb="有 .editorconfig — 你为同事着想。", axis_contrib={"P_R": +1})


@rule
def r_ssh_config(s: ScanResult):
    if not s.has("ssh_config"):
        return
    txt = s.text("ssh_config")
    hosts = len(re.findall(r"^Host\s+\S", txt, flags=re.MULTILINE))
    if hosts >= 10:
        yield Trait(id="ssh_many", label="跳板机老司机", blurb=f"ssh config 里 {hosts} 个 Host — 你活在网线里。", axis_contrib={"E_M": -1})
    if re.search(r"ControlMaster", txt):
        yield Trait(id="ssh_mux", label="连接复用大师", blurb="ControlMaster 玩家 — 你讨厌每次都 handshake。", axis_contrib={"P_R": +1})
    if re.search(r"ForwardAgent\s+yes", txt):
        yield Trait(id="ssh_fwd_agent", label="信任链延伸者", blurb="ForwardAgent yes — 方便 vs 安全，你选了方便。", axis_contrib={"P_R": -1})


@rule
def r_terminal_emulator(s: ScanResult):
    if s.has("alacritty"):
        yield Trait(id="alacritty", label="Rust 信徒", blurb="Alacritty 用户 — 终端都要 GPU 加速。", axis_contrib={"T_C": +1})
    if s.has("kitty"):
        yield Trait(id="kitty", label="Kitty 高级玩家", blurb="kitty + 图像协议 — 你在终端里看图。", axis_contrib={"T_C": +2})
