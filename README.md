# Interactive Web Slides — turn complex material into knowledge anyone can take in

**An AI agent skill that reads a long, dense source (a PDF report, a white paper, a Markdown doc, a DOCX, a web page) and rebuilds it as a single-file, animated HTML slide deck: one idea per slide, every slide with a moving diagram tied to its numbers.**

**Works with Claude Code, OpenAI Codex (GPT), Google Antigravity and Grok CLI.** The skill follows the open Agent Skills format (a folder with a `SKILL.md`), and the deck is built by plain Python scripts, so any coding agent that can read the instructions and run Python can use it. The author uses this same copy with all four.

Most reports are hard to absorb: 40 pages, mixed charts, key numbers buried in paragraphs. This skill does what a good teacher does. It reads everything, picks out the ideas that matter, gives each idea its own slide with a short headline, a plain-language explanation and a picture that *moves* to show the point (a bar that grows, a flow that runs, a dot that travels along a process). The result opens in any browser, works on a phone, and needs no internet.

![Eleven built-in themes, captured from a real browser](docs/screenshots/00-eleven-themes.png)

---

## What it turns complexity into

These are real decks built with this skill (content is in Vietnamese, the language the author teaches in; the skill works for any language).

### A management essay → 18 slides a CEO reads in 5 minutes
Source: a long article about how AI changes competitive advantage for small companies. The deck opens with three lines — *the problem, what this solves, what you will learn* — then one idea per slide.

| Cover | "100 ideas a month → pick the right 3" |
|---|---|
| ![](docs/screenshots/01-knowledge-cover.jpg) | ![](docs/screenshots/02-knowledge-100-ideas-to-3.jpg) |

### A technical guide on "always-on" AI agents → a blueprint-style deck
Source: an engineering article on agents that watch, remind and report by themselves. Abstract parts (event inbox, timers, memory, permissions) become a labelled diagram, then a five-step flow like a shop counter receiving orders.

| Cover | Five-step flow, explained as a shop counter |
|---|---|
| ![](docs/screenshots/03-blueprint-cover.jpg) | ![](docs/screenshots/04-blueprint-flow.jpg) |

### A corporate white paper → side-by-side comparisons
Source: a white paper on running 237 AI agents like a department. "AI as a tool" vs "AI as an employee" becomes two cards you compare at a glance.

![](docs/screenshots/05-whitepaper-comparison.jpg)

### A product's quality-check system → a layered picture
Source: internal docs of an AI product tester. Four technical layers are drawn like a factory inspection line, with a real screenshot beside them.

![](docs/screenshots/06-product-qa-layers.jpg)

### Light and dark, same deck
Every deck switches between light and dark live (button ◐ or key `T`).

| Dark cover | Dark architecture diagram | Dark loop + chart |
|---|---|---|
| ![](docs/screenshots/07-dark-cover.jpg) | ![](docs/screenshots/08-dark-architecture.jpg) | ![](docs/screenshots/09-dark-loop-and-chart.jpg) |

---

## Why it makes knowledge easier to take in

- **One idea per slide.** Long sections are split until each slide says one thing. Headlines are full sentences that state the conclusion, not labels.
- **Every slide has a picture, and the picture moves.** A hard rule, checked by script: each slide needs an SVG figure and at least one looping animation tied to its data. Motion shows *what changes*, so the eye understands before reading.
- **Numbers are never invented.** The source is extracted first (including data hidden in JavaScript on web pages); every figure keeps its unit, period and source. Anything the skill calculated is marked as such on the slide.
- **Built for real readers.** Swipe on a phone, arrow keys on a laptop, an outline menu (☰), a link to every single slide (`#s5`), and a ✦ button (key `M`) to turn animation off.
- **One file, no internet.** Fonts, themes and scripts are embedded. Email it, put it on a USB stick, open it offline.

## Features

- Input: `.md`, `.pdf`, `.docx`, `.txt`, or a URL (pages rendered by JavaScript are read with a real browser).
- 11 themes, switchable live by the viewer (button ◈ or key `P`): `gbe-cam` (default), `split-keynote`, `neural-cockpit`, `magazine-cover`, `arch-whitepaper`, `cyber-terminal`, `sketch-board`, `risk-audit`, `zine-brutal`, `luxury-atelier`, `story-timeline`. See `references/themes.md`.
- A library of animated graphics in `scripts/gfx.py`: vertical and horizontal bars, donuts, ranges, step flows, moving dots, pulses, icons, count-up numbers.
- Layout helpers in `scripts/deck_kit.py`: cards, KPI rows, two-column layouts, tiles, callouts, embedded screenshots.
- Two automatic checkers:
  - `scripts/validate_deck.py` — every slide has a figure, a looping animation and staged reveals.
  - `scripts/screenshot_check.py` — opens the deck on desktop (1280×720) and phone (390×780), in light and dark, and reports overflow, overlapping labels, labels outside a chart, JavaScript errors, any network request, and slides that do not move.
- **Web-to-web branch** (`web-to-web/`): keep an existing HTML report exactly as it is, and only split it into sub-pages and add motion.

## Install

Requirements: one of the agents below, Python 3, and Playwright for source extraction and the screenshot check.

```bash
pip install playwright pillow
playwright install chromium
```

Clone the skill into the skills folder of the agent you use:

| Agent | Skills folder |
|---|---|
| Claude Code | `~/.claude/skills/` (or `.claude/skills/` inside one project) |
| OpenAI Codex (GPT) | `~/.agents/skills/` or `~/.codex/skills/` (or `.agents/skills/` inside one project) |
| Google Antigravity | `~/.agents/skills/` (shared Agent Skills folder) |
| Grok CLI | `~/.grok/skills/` |

```bash
# example for Claude Code; change the target folder for the other agents
git clone https://github.com/tunggiang198788-netizen/interactive-web-slides.git ~/.claude/skills/interactive-web-slides
```

One copy can serve several agents: clone it once and point a symlink (or a Windows junction) from each folder to it. If your agent has no skills folder, just tell it: *"Read `SKILL.md` in this folder and follow it."*

Claude Code only, optional: copy `web-slide-builder.md` into `.claude/agents/` for a dedicated sub-agent.

## Use

In Claude Code, Codex, Antigravity or Grok, just ask:

> Turn `report.pdf` into a web slide deck.
> Make an HTML slide deck from https://example.com/article, theme `magazine-cover`.
> Summarise this Markdown file as an animated deck for our CEO.

The agent follows `SKILL.md`: extract the source → plan one idea per slide → write a small Python content script → build → run both checkers → hand you the HTML file.

Try the bundled 33-slide example yourself:

```bash
cd ~/.claude/skills/interactive-web-slides
python3 examples/genz_deck_content.py demo.html
python3 scripts/validate_deck.py demo.html
python3 scripts/screenshot_check.py demo.html shots/
```

Viewer shortcuts: `← →` move · `O` outline · `T` light/dark · `P` theme · `M` motion on/off · `F` full screen.

## Good to know

- The skill's instructions, code comments and checker messages are written in **Vietnamese**. Claude, GPT, Gemini and Grok all read them without trouble and can build decks in any language; just ask for English slides.
- The default copyright line on the cover is `© 2026 Agent Video Gbe AI Hub`. Change it with the environment variable `DECK_COPYRIGHT="© 2026 Your Name"`, or set it to an empty string to hide it.
- A few sections in `SKILL.md` (turning a deck into a video, publishing to the author's site) refer to the author's own toolchain and paths. They are not needed to build decks; ignore them or delete them.
- `CHANGELOG.md` records every version and the design lessons behind it.

## Repository layout

```
SKILL.md                 instructions the agent follows
assets/deck-shell.html   the deck frame (navigation, outline, motion, light/dark)
assets/themes/*.css      11 themes
assets/fonts/            embedded fonts (Be Vietnam Pro, JetBrains Mono)
scripts/                 deck_kit.py, gfx.py, extract_source.py, validate_deck.py, screenshot_check.py
references/              theme guide, graphic catalogue
examples/                a full 33-slide example
web-to-web/              branch that animates an existing web page without rebuilding it
docs/screenshots/        images used in this README
```

## Credits and licences

- © 2026 **CLB GBE AI Hub**. Built with Claude Code, Antigravity, Codex and Grok.
- Code and docs: [MIT License](LICENSE) — free to use, change and share, including commercially; keep the copyright notice. The fonts are not covered by the MIT licence (see below).
- Fonts: [Be Vietnam Pro](https://github.com/bettergui/BeVietnamPro) and [JetBrains Mono](https://github.com/JetBrains/JetBrainsMono), both under the SIL Open Font License 1.1 — see `assets/fonts/OFL.txt`.
