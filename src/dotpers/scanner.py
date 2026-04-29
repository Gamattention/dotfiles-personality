"""Scan dotfiles from the user's home (or a given root)."""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional


# File key -> list of candidate paths (relative to home)
DOTFILE_MAP: Dict[str, List[str]] = {
    "vimrc": [".vimrc", ".vim/vimrc"],
    "nvim": [".config/nvim/init.lua", ".config/nvim/init.vim"],
    "zshrc": [".zshrc"],
    "bashrc": [".bashrc", ".bash_profile"],
    "fish": [".config/fish/config.fish"],
    "gitconfig": [".gitconfig"],
    "tmux": [".tmux.conf", ".config/tmux/tmux.conf"],
    "editorconfig": [".editorconfig"],
    "ssh_config": [".ssh/config"],
    "alacritty": [".config/alacritty/alacritty.toml", ".config/alacritty/alacritty.yml"],
    "kitty": [".config/kitty/kitty.conf"],
    "starship": [".config/starship.toml"],
}


@dataclass
class ScanResult:
    """Collected content from a user's dotfiles (contents stay local)."""

    root: Path
    files: Dict[str, str] = field(default_factory=dict)  # key -> content
    paths_found: Dict[str, Path] = field(default_factory=dict)

    def has(self, key: str) -> bool:
        return key in self.files

    def text(self, key: str) -> str:
        return self.files.get(key, "")

    def any_of(self, *keys: str) -> bool:
        return any(k in self.files for k in keys)

    def keys_found(self) -> List[str]:
        return sorted(self.files.keys())


def scan(root: Optional[Path] = None, max_bytes: int = 256 * 1024) -> ScanResult:
    """Scan dotfiles under root (default: $HOME). Truncates big files."""
    home = root or Path.home()
    result = ScanResult(root=home)
    for key, candidates in DOTFILE_MAP.items():
        for rel in candidates:
            p = home / rel
            if p.is_file():
                try:
                    data = p.read_bytes()[:max_bytes]
                    text = data.decode("utf-8", errors="replace")
                except OSError:
                    continue
                result.files[key] = text
                result.paths_found[key] = p
                break  # first match wins per key
    return result
