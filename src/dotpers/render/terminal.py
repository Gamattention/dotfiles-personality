"""Rich terminal rendering of the personality card."""
from __future__ import annotations

from typing import List

from rich.align import Align
from rich.console import Console, Group
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

from ..persona import Persona, AXES
from ..rules.base import Trait


def render(console: Console, persona: Persona, traits: List[Trait], files_found: List[str]) -> None:
    # Top: big persona name
    title = Text()
    title.append(f"{persona.code}\n", style="bold magenta")
    title.append(f"{persona.name}", style="bold cyan")
    top = Align.center(title)

    # Axes bars
    axes_table = Table.grid(padding=(0, 2))
    axes_table.add_column(justify="right", style="dim")
    axes_table.add_column()
    axes_table.add_column(justify="left", style="dim")

    for axis, (pos_l, neg_l, pos_n, neg_n) in AXES.items():
        score = persona.axis_scores[axis]
        bar_width = 20
        # center-anchored bar
        # score range roughly -6..+6, clamp
        s = max(-6, min(6, score))
        pos = int(round((s + 6) / 12 * bar_width))
        bar = "─" * pos + "◉" + "─" * (bar_width - pos)
        color = "cyan" if score >= 0 else "yellow"
        axes_table.add_row(
            f"[{color}]{neg_n}[/{color}]",
            f"[{color}]{bar}[/{color}]",
            f"[{color}]{pos_n}[/{color}]",
        )

    # Traits
    traits_renderables = []
    for t in traits[:12]:
        line = Text()
        line.append("▸ ", style="bold green")
        line.append(t.label, style="bold")
        line.append(f"  {t.blurb}", style="dim white")
        traits_renderables.append(line)
    if not traits:
        traits_renderables.append(Text("(扫到的 dotfiles 太干净/太少，没匹配到规则)", style="dim"))

    # Files found
    found_line = Text(f"Scanned: {', '.join(files_found) or '(none)'}", style="dim")

    content = Group(
        top,
        Text(""),
        axes_table,
        Text(""),
        Text("── 人格标签 " + "─" * 40, style="dim"),
        *traits_renderables,
        Text(""),
        found_line,
    )

    panel = Panel(
        content,
        title="[bold]⚡ dotfiles-personality[/bold]",
        subtitle="[dim]github.com/Gamattention/dotfiles-personality[/dim]",
        border_style="magenta",
        padding=(1, 3),
    )
    console.print(panel)
