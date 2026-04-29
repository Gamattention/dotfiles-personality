"""Smoke test: build a fake dotfiles tree and verify the pipeline runs."""
from __future__ import annotations

from pathlib import Path

from dotpers.scanner import scan
from dotpers.rules import base as _base  # noqa: F401
from dotpers.rules import vim as _vim  # noqa: F401
from dotpers.rules import shell as _shell  # noqa: F401
from dotpers.rules import git as _git  # noqa: F401
from dotpers.rules import misc as _misc  # noqa: F401
from dotpers.rules.base import evaluate
from dotpers.persona import compute_persona


def _write(root: Path, rel: str, content: str) -> None:
    p = root / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content)


def test_vim_heavy_user(tmp_path: Path):
    _write(tmp_path, ".vimrc", """
        syntax on
        set tabstop=2
        set relativenumber
        let mapleader = " "
        call plug#begin('~/.vim/plugged')
        Plug 'junegunn/fzf'
        call plug#end()
    """)
    _write(tmp_path, ".gitconfig", """
[user]
    email = a@b.com
    signingkey = ABCD
[commit]
    gpgsign = true
[pull]
    rebase = true
[alias]
    st = status
    co = checkout
    br = branch
    ci = commit
    lg = log --oneline --graph
""")
    _write(tmp_path, ".zshrc", """
        plugins=(git docker kubectl fzf z zsh-autosuggestions zsh-syntax-highlighting tmux history-substring-search vi-mode)
        alias gti='git'
        alias gst='git status'
        alias ll='ls -la'
        bindkey -v
        eval "$(starship init zsh)"
    """)
    _write(tmp_path, ".config/starship.toml", "")
    result = scan(root=tmp_path)
    traits = evaluate(result)
    persona = compute_persona(traits)

    assert len(traits) >= 5
    assert len(persona.code) == 4
    trait_ids = {t.id for t in traits}
    # We definitely configured these
    assert "tab2" in trait_ids
    assert "gpg" in trait_ids
    assert "shell_vi_mode" in trait_ids
    assert "starship" in trait_ids
    assert "plugins_many" in trait_ids


def test_empty_home(tmp_path: Path):
    result = scan(root=tmp_path)
    traits = evaluate(result)
    persona = compute_persona(traits)
    # Still should produce a persona (may be mostly rule: no_vim, no_gitconfig)
    assert isinstance(persona.code, str) and len(persona.code) == 4
