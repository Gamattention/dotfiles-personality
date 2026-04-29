<div align="center">

# 🎭 dotfiles-personality

**Your dotfiles say more about you than your LinkedIn.**

Scan your `~/.vimrc`, `~/.zshrc`, `~/.gitconfig` and friends.
Get a 4-letter **developer MBTI**, a dozen witty personality tags, and a card worth sharing.

```bash
pipx install dotfiles-personality
dotfiles-personality
```

![demo](docs/demo.png)

</div>

---

## Why?

Because **"I use arch btw"** is boring. Your dotfiles hold the real story:

- You set `tabstop=2` → *空间节俭派*
- You defined `alias gti='git'` → *手抖修复工程师*
- `commit.gpgsign = true` → *偏执安全人格*
- 11 zsh plugins → *插件收集控*
- `prefix C-a` in tmux → *GNU screen 遗老*

Then we score you across 4 axes and hand you a 4-letter code. Like MBTI, but for
people who argue about tabs vs spaces.

## The 4 axes

| Axis | ← Negative | Positive → |
|---|---|---|
| **V_T** | **T**erminal 纯血 | **V**isual 依赖 |
| **E_M** | **M**inimal 极简 | **E**xtensive 多装备 |
| **T_C** | t**R**aditional 守旧 | **C**utting-edge 求新 |
| **P_R** | **R**elaxed 松弛 | **P**aranoid 偏执 |

Example codes:
- `TMCP` → 终端苦行僧（纯血终端 + 极简 + 新潮 + 偏执）
- `VECR` → 主题切换专家（图形界面党 + 装得多 + 新潮 + 松弛）
- `TMRR` → 佛系命令行（终端纯血 + 极简 + 守旧 + 松弛）

## Install

```bash
# Recommended
pipx install dotfiles-personality

# Or pip (in a venv)
pip install dotfiles-personality

# With PNG card export (coming in v0.2)
pipx install "dotfiles-personality[image]"
```

## Usage

```bash
# Scan your home and render the card
dotfiles-personality

# JSON output (for CI / blog posts / automation)
dotfiles-personality --json

# Scan a different home (useful for testing with fake dotfiles)
dotfiles-personality --home /path/to/fake/home
```

## Privacy

**Zero network.** By design:

- We only read files, never upload them
- We don't even print file *contents* — only derived tags and counts
- No telemetry
- Runs completely offline

Your `.ssh/config` hostnames, your git email, your secrets — they never leave your machine.

## What gets scanned

| File | What we learn |
|---|---|
| `.vimrc` / `nvim/init.lua` | tab width, syntax, plugin manager, leader key |
| `.zshrc` / `.bashrc` / `fish/config.fish` | shell, framework, plugins, aliases, vi-mode |
| `.gitconfig` | editor, GPG signing, pull.rebase, aliases |
| `.tmux.conf` | prefix key |
| `.ssh/config` | host count, ControlMaster, ForwardAgent |
| `.editorconfig` | team-player indicator |
| `alacritty/kitty/starship` | which terminal toys you own |

We **never** read anything in `~/.ssh/*_rsa`, env files, password stores, or anything that isn't a known config.

## Share it

The whole point is to laugh and show off. We suggest:

> I'm a **TMCP** — 终端苦行僧. What's your dotfiles MBTI? 🎭
> 
> `pipx install dotfiles-personality && dotfiles-personality`
> 
> github.com/Gamattention/dotfiles-personality #dotfilesMBTI

## Contributing

PRs welcome. Especially:

- **New rules** (`src/dotpers/rules/*.py`) — see existing rules as templates
- **New persona names** for the 16 codes (`persona.py`)
- **Translations** (currently Chinese + English mixed, could be split)
- **PNG card renderer** (via Pillow)

## Roadmap

- [x] Rule engine + 30+ rules
- [x] 4-axis MBTI computation
- [x] Rich terminal card
- [ ] PNG card export (shareable OG image)
- [ ] `npx dotfiles-personality` wrapper for JS crowd
- [ ] Optional LLM-generated personalized roast (Ollama/OpenAI)
- [ ] Web version: upload + share unique URL

## License

MIT © Gamattention

---

*No dotfiles were harmed in the making of this tool.*
