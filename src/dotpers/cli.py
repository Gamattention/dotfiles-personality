"""dotfiles-personality CLI entrypoint."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from rich.console import Console

from .scanner import scan
# import rule modules so decorators register
from .rules import base as _base  # noqa: F401
from .rules import vim as _vim  # noqa: F401
from .rules import shell as _shell  # noqa: F401
from .rules import git as _git  # noqa: F401
from .rules import misc as _misc  # noqa: F401
from .rules.base import evaluate
from .persona import compute_persona
from .render.terminal import render as render_terminal


def main(argv=None):
    p = argparse.ArgumentParser(
        prog="dotfiles-personality",
        description="Scan your dotfiles and reveal your developer personality.",
    )
    p.add_argument("--home", type=Path, default=None, help="override scan root (default: $HOME)")
    p.add_argument("--json", action="store_true", help="machine-readable JSON output")
    p.add_argument("--no-scan-info", action="store_true", help="don't show which files were scanned")
    args = p.parse_args(argv)

    result = scan(root=args.home)
    traits = evaluate(result)
    persona = compute_persona(traits)

    if args.json:
        payload = {
            "persona": {
                "code": persona.code,
                "name": persona.name,
                "axis_scores": persona.axis_scores,
                "axis_explanations": persona.axis_explanations,
            },
            "traits": [
                {"id": t.id, "label": t.label, "blurb": t.blurb, "axis_contrib": t.axis_contrib}
                for t in traits
            ],
            "files_found": result.keys_found(),
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0

    console = Console()
    files_found = [] if args.no_scan_info else result.keys_found()
    render_terminal(console, persona, traits, files_found)
    console.print()
    console.print("[dim]💡 Tip: 截图发朋友圈/Twitter，附上你的代号。#dotfilesMBTI[/dim]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
