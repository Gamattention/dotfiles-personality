# dotfiles-personality

> Your dotfiles say more about you than your LinkedIn.

## 一句话
扫描你的 dotfiles，生成一张**分享卡片**：你的开发者人格、隐藏癖好、性格标签。

## 爆款设计
核心产出 **不是** CLI 输出，而是一张 **分享卡片**（PNG/SVG）：
- 顶部：一个"开发者 MBTI" 风格的 4 字母代号（如 `VPTR`）+ 有趣人设名（"键盘禁欲主义者"）
- 中段：5-8 条"人格标签"+ 有趣洞察（如 "你写了 42 个 alias，其中 7 个是 typo 修正：`gti`, `gst`..."）
- 底部：统计数字 + 二维码（github.com/.../dotfiles-personality）

用户的传播链条：
1. `npx dotfiles-personality` → 10 秒出卡片
2. 惊呼"卧槽太准了"
3. 截图发 Twitter/即刻/V2EX
4. 附带"我是 VPTR，你呢？" → 别人点进来也跑
5. 我们的 star 曲线起飞

## MVP 范围（v0.1）
能跑、出卡片、好玩。**不接 LLM 也能工作**，接了更好玩。

### Phase 1：规则引擎（无需 LLM）
扫描这些文件，统计硬指标：
- `.vimrc` / `.config/nvim/init.lua`
- `.zshrc` / `.bashrc` / `.config/fish/config.fish`
- `.gitconfig`
- `.tmux.conf`
- `.editorconfig`
- `.ssh/config`（只看结构不看内容）

出 20+ 条规则，每条规则 = 一个性格标签。例子：
- `vimrc` 里有 `:set tabstop=2` → "空间节俭派"
- `vimrc` 里没 `:syntax on` → "高冷极简主义"
- `zshrc` 里 plugins 超过 10 个 → "贪多嚼烂型"
- `gitconfig` 里改了 `editor = code` → "叛徒"（开玩笑）
- alias 数量 > 50 → "键盘 RSI 预防专家"
- 有 `commit.gpgsign = true` → "偏执型安全人格"
- `tmux.conf` 里 prefix 改成 Ctrl-a → "GNU screen 遗老"

### Phase 2：MBTI 生成
4 个维度，每个维度用规则打分：
- **V**isual ↔ **T**erminal   （图形依赖 vs 终端纯血）
- **E**xtensive ↔ **M**inimal （一堆插件 vs 极简配置）
- **T**raditional ↔ **C**utting-edge （bash/vim vs zsh/neovim/fish）
- **P**aranoid ↔ **R**elaxed （GPG/2FA/严格权限 vs 裸奔）

得到 4 字母代号（如 TMCP = "Terminal-Minimal-Cutting-edge-Paranoid"）

### Phase 3：LLM 增强（可选）
如果用户提供 API key（或本地 Ollama），LLM 基于规则结果生成：
- 更生动的人设名和自嘲
- 2-3 条个性化金句

### Phase 4：卡片渲染
用 Python + Pillow，或 HTML + Playwright 截图。
- 固定 1200x630（Twitter/OG 最佳尺寸）
- 深色主题，终端风格，像素字体 or JetBrains Mono
- 留底部二维码 + 仓库地址

## 关键非功能
- **零网络默认**：只读文件，不上传任何东西（隐私！）
- **脱敏**：处理时屏蔽 path、hostname、email、IP
- **轻依赖**：纯 Python，一行 `pipx install` / `npx` 起飞
- **跨平台**：macOS / Linux / WSL

## 反爆款陷阱
- ❌ 不要联网上传任何 dotfiles 内容（隐私事故）
- ❌ 不要让用户填表单，必须 **一行命令**
- ❌ 不要输出真实配置细节到卡片上（防止 leak）
- ✅ 只输出标签和统计数字

## 技术栈
- Python 3.10+（生态好）
- `pillow` 画卡片
- 无外部 API 必需（LLM 可选）
- `rich` 做终端输出美化

## 仓库 & 发布
- `Gamattention/dotfiles-personality`
- 发布目标：Show HN + V2EX + 即刻 + 微博技术圈

## 名字候选
- `dotfiles-personality` ✅（清晰）
- `.mbti`（极客向，但搜不到）
- `dotscan`
- `rc-astrology`（哈哈哈，但不严肃）

