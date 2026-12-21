<p align="center">
  <img src="docs/images/hero-banner.png" alt="Read My Mind — turn everyday ideas into expert action" width="100%">
</p>

<h1 align="center">Read My Mind</h1>

<p align="center"><strong>Describe the result you want. Let your AI agent work out how to achieve it.</strong></p>

<p align="center">
  <a href="https://github.com/Bh0ps/read-my-mind/releases/latest/download/read-my-mind.zip"><strong>Download the skill</strong></a> ·
  <a href="#installation">Installation</a> ·
  <a href="#visual-atlases">Visual atlases</a> ·
  <a href="docs/SECURITY-VERIFICATION.md">Verification</a>
</p>

<p align="center">
  <img alt="Agent Skills" src="https://img.shields.io/badge/Agent%20Skills-Compatible-2F9D7E?style=flat-square">
  <img alt="Codex and Claude" src="https://img.shields.io/badge/Hosts-Codex%20%26%20Claude-253B35?style=flat-square">
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/License-MIT-E89A2F?style=flat-square"></a>
  <a href="docs/SECURITY-VERIFICATION.md"><img alt="Release scan: no threats detected" src="https://img.shields.io/badge/Release%20scan-No%20threats%20detected-2F9D7E?style=flat-square"></a>
</p>

Read My Mind is a free, reusable [Agent Skill](https://agentskills.io/) for OpenAI Codex and Claude. It's designed for people who have a clear idea of what they want to make and may be unfamiliar with the technical vocabulary, tools or specialist workflows needed to create it.

Ask for a game that feels alive, a trades website that looks professional, a 3D bubbly interface or a cleaner business tracker. Read My Mind helps your agent identify the intent, choose a professional perspective, consult the right tools and references, and check the actual result.

| 30 expert roles | 55 visual directions and HUD specimens | 233 illustrated technical concepts | 89 plain-language mappings |
|:---:|:---:|:---:|:---:|
| Practical responsibilities, methods and checks | Game art, websites and complete gameplay HUDs | 185 cross-domain diagrams + 48 HUD components | Everyday phrasing mapped to technical concepts |

**New in v2.2:** dedicated guides for Unreal Engine, game fun and player motivation, ethical monetization, 15 complete HUD patterns, an illustrated vocabulary, agent workflow coaching and prompt-to-result preference review.

## The vibe-coding origin story

<p align="center">
  <img src="docs/images/vibe-coding-inspiration.png" alt="Playful illustrated caricature of xQc yelling at a confused AI assistant" width="540">
  <br><em>When the vibe is clear but the technical vocabulary isn't.</em>
</p>

Inspired by [xQc's vibe-coding streams](https://www.youtube.com/watch?v=xn62VNS-IsM), and especially [this wonderfully chaotic slop-prompt clip](https://www.youtube.com/shorts/gzNIu1_665w). Watching someone try to explain a game to an AI in the middle of a full-blown streamer moment was hilarious and relatable. I thought: what if the agent could figure out the technical words, learn what you've liked before, and use the right professional approach when all you've got is a vague idea of what good looks like?

That's the joke, and that's the idea behind Read My Mind. The illustration is original AI-generated parody. This is an independent community project inspired by the streams.

## See it in action

| You say | Read My Mind helps the agent understand |
|---|---|
| “Make my building company's website proper, with soft 3D clickable boxes.” | A trades website with restrained clay-style UI, clear service navigation, genuine business details and a usable enquiry path. |
| “I want a steampunk world, crisp pixel graphics and a bubbly HUD.” | A coherent industrial environment direction, deliberate pixel rendering choices and rounded, readable game-interface components. |
| “This feels slow and clunky on my phone.” | Inspect real performance and input behavior, identify the bottleneck, make targeted improvements and verify responsive use. |
| “Make this spreadsheet easier to run my business with.” | Discover the existing workflow, clarify data definitions, improve input and reporting structures, and check the calculations. |
| “Do it in the style I usually like.” | Use relevant, accessible previous feedback and approved examples, account for the current project's context and identify meaningful uncertainty. |

## Installation

Choose your host. The same `read-my-mind/` folder contains the instructions, specialist references and visual assets.

### Option 1 — Download the ZIP

1. [Download `read-my-mind.zip`](https://github.com/Bh0ps/read-my-mind/releases/latest/download/read-my-mind.zip).
2. Extract its `read-my-mind/` folder for a local installation. Choose **one** of the personal or project locations below, or upload the ZIP directly to Claude.

| Host | Personal installation | Project installation |
|---|---|---|
| **Codex** | `~/.agents/skills/read-my-mind/` | `.agents/skills/read-my-mind/` |
| **Claude Code** | `~/.claude/skills/read-my-mind/` | `.claude/skills/read-my-mind/` |

The resulting folder should contain `SKILL.md` directly. On Windows, `~` refers to your user home directory. If the skill does not appear, restart your agent or reload its skills where supported.

**Codex:** invoke `$read-my-mind` followed by your request, or ask Codex to use Read My Mind when interpreting your project.

**Claude Code:** invoke `/read-my-mind` followed by your request, or ask Claude Code to use Read My Mind when it matches the task.

**Claude web / desktop:** if custom skills are available for your account, enable code execution where required. Open **Plugins → Add → Upload plugin** and choose the release ZIP. If your sidebar still shows Customize, use **Customize → Skills → + → Create skill → Upload a skill**. Then ask Claude to use Read My Mind. The ZIP contains the skill folder at its root. Eligible Claude Code versions can also sync enabled account skills when signed into the same Claude account.

Official guides: [Codex skills](https://learn.chatgpt.com/docs/build-skills), [Claude Code skills](https://code.claude.com/docs/en/skills), [Claude custom skill upload](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

### Option 2 — Install from the skills CLI

The third-party [Vercel skills CLI](https://github.com/vercel-labs/skills) can copy the skill into your project's agent directory. Requires Node.js 22.20 or newer. Review the repository and CLI source before installing.

```bash
# Codex
npx skills add Bh0ps/read-my-mind --skill read-my-mind -a codex

# Claude Code
npx skills add Bh0ps/read-my-mind --skill read-my-mind -a claude-code
```

Add `-g` for a personal installation across projects. The CLI is optional. The ZIP/manual route requires no package manager.

## How it works

Read My Mind supplies a focused interpretation and execution guide, then loads the references relevant to the specific request.

```mermaid
flowchart LR
    A[Plain-English request] --> B[Project and preference evidence]
    B --> C[Technical intent and expert perspective]
    C --> D[Targeted tools and references]
    D --> E[Implementation and observable checks]
```

1. **Understand your goal.** Inspect the current project, the intended result, the audience and any constraints that matter.
2. **Personalize with evidence.** Prefer your current directions, relevant corrections and approved previous examples when the host can supply them.
3. **Choose expertise.** Select the professional responsibilities and techniques needed for the task, such as a gameplay programmer, technical artist or trades website specialist.
4. **Route to useful tools.** Consult the capability directory and relevant references, choose available skills or tools, and adapt to the existing project.
5. **Coach and track.** When a complex project needs direction, suggest the right host planning or goal feature and a GitHub-flavored Markdown checklist with a measurable finish line.
6. **Deliver and verify.** Make practical reversible choices, ask only material unresolved questions, produce the requested result and check it through appropriate previews or tests.

### Professional reference library

The 30 expert roles are organized into six domain guides. Each covers relevant evidence, responsibilities, workflow, technical terminology, tools to consider and verification.

| Domain | Example specialties |
|---|---|
| [Web and business websites](read-my-mind/references/experts/web.md) | Trades sites, frontend development, UX/UI and local discovery |
| [Gameplay and game development](read-my-mind/references/experts/games.md) | Gameplay, physics, environment, rendering, UI, engines and performance |
| [Software](read-my-mind/references/experts/software.md) | Full-stack architecture, debugging, infrastructure and application delivery |
| [Creative work](read-my-mind/references/experts/creative.md) | Brand, visuals, video and content production |
| [Business and data](read-my-mind/references/experts/business-data.md) | Analysis, reporting, spreadsheets, commerce and workflow improvement |
| [Physical and learning projects](read-my-mind/references/experts/physical-learning.md) | CAD, prototypes, documentation and educational material |

See the [expert routing guide](read-my-mind/references/expert-routing.md), [plain-language domain map](read-my-mind/references/domain-language.md) and [tool directory](read-my-mind/references/tool-directory.md) for detailed coverage. Tool names are discoverable examples. Your agent chooses from the capabilities actually available to it.

## Visual atlases

All four atlases are included in the download. Open their HTML files in a browser to browse styles, search terminology and inspect the construction of each scene or interface. The associated Markdown references let the agent consult the same visual concepts while working on a project.

### Game Art Style Atlas

<img src="docs/images/art-gallery-desktop.png" alt="Game Art Style Atlas with searchable steampunk, dieselpunk, solarpunk and cyberpunk style cards" width="100%">

<img src="docs/images/art-detail-desktop.png" alt="Steampunk detail inspector with brass machinery, close-up thumbnails and technical art terminology" width="100%">

Twenty game-art directions cover steampunk, pixel art, low-poly, voxel, hand-painted fantasy, cel shading, painterly and more. Each contains a world scene, three labeled detail close-ups, technical characteristics, material and rendering choices, and production checks.

**[Download the standalone art atlas](https://github.com/Bh0ps/read-my-mind/releases/latest/download/game-art-style-atlas.html)** · Open locally: `read-my-mind/assets/game-art-style-atlas.html` · [Technical style guide](read-my-mind/references/art-styles.md)

<details>
<summary>Explore all five original game-art reference boards</summary>

#### Worldbuilding aesthetics

![Steampunk, dieselpunk, solarpunk and cyberpunk: four original environment concepts and material close-ups](read-my-mind/assets/art-styles/board-01.png)

#### Geometric and retro media

![Pixel art, voxel, low-poly and early-console retro 3D with detail views](read-my-mind/assets/art-styles/board-02.png)

#### 3D rendering and texture styles

![Photorealistic PBR, stylized 3D, hand-painted fantasy and cel-shaded/toon environments](read-my-mind/assets/art-styles/board-03.png)

#### Illustration and craft

![Painterly 2D, anime-inspired, vector flat and clay miniature art directions](read-my-mind/assets/art-styles/board-04.png)

#### Genre and mood directions

![Gothic dark fantasy, post-apocalyptic, noir monochrome and cozy storybook concepts](read-my-mind/assets/art-styles/board-05.png)

The boards are original AI-generated reference illustrations for this skill. They illustrate art-direction concepts and potential material treatments. In-engine renders depend on the target engine and implementation.

</details>

### Website and Game UI Style Atlas

<img src="docs/images/ui-gallery-desktop.png" alt="UI Style Atlas with Flat Minimal, Claymorphism and Glassmorphism interface examples" width="100%">

<img src="docs/images/ui-detail-desktop.png" alt="Claymorphism inspector showing an enlarged UI button with diffuse depth and technical component notes" width="100%">

Explore 11 web and application interfaces plus nine game UI directions. Every specimen has three actual component-level close-ups. The browser examples demonstrate materials, typography, spacing, controls and interaction patterns, including soft 3D, glass, pixel, fantasy, sci-fi and tactical HUD directions.

**[Download the standalone UI atlas](https://github.com/Bh0ps/read-my-mind/releases/latest/download/ui-style-atlas.html)** · Open locally: `read-my-mind/assets/ui-style-atlas.html` · [Technical UI style guide](read-my-mind/references/ui-styles.md)

### Game HUD Atlas

<img src="docs/images/hud-styles-desktop.png" alt="Game HUD Atlas with original examples of tactical shooters, fantasy action RPGs, sci-fi and more" width="100%">

<img src="docs/images/hud-glossary-desktop.png" alt="HUD technical vocabulary with individual illustrations and practical design notes" width="100%">

Fifteen complete, original HUD specimens span genre and style patterns including minimalist, diegetic, tactical, colorful, fantasy, racing and accessible mobile controls. Forty-eight dedicated illustrated HUD terms explain components, layout, state feedback, navigation, input and accessibility. Browse by category and inspect each picture at full size.

**[Download the standalone HUD atlas](https://github.com/Bh0ps/read-my-mind/releases/latest/download/game-hud-atlas.html)** · [HUD design guide](read-my-mind/references/game-huds.md)

### Illustrated Technical Vocabulary

<img src="docs/images/visual-terms-gallery-desktop.png" alt="Illustrated vocabulary atlas with original technical diagrams for game design, engine features and agent workflows" width="100%">

<img src="docs/images/visual-terms-inspector-desktop.png" alt="Expanded visual terminology diagram inspector with definition and use guidance" width="100%">

Explore 185 original concept pictures across nine disciplines, including game design, monetization, gameplay systems, Unreal Engine, rendering, UI, software, data and workflow. Every indexed term has a diagram, a plain-English definition and practical advice. For example, [global illumination](read-my-mind/assets/technical-terms/global-illumination.png) illustrates bounced light and [core game loop](read-my-mind/assets/technical-terms/core-loop.png) shows how player actions and outcomes connect.

**[Download the standalone terminology atlas](https://github.com/Bh0ps/read-my-mind/releases/latest/download/visual-terminology-atlas.html)** · [Illustrated terminology index](read-my-mind/references/visual-terminology.md)

## Game development and the agent workflow

The game-focused guides help your agent translate “make it fun” into a playable core loop, clear feedback, motivating progression, meaningful choices, onboarding, accessible controls and actual playtests. They explain game economy balance and optional, transparent monetization appropriate to the audience and platform. The Unreal Engine reference covers Blueprint, C++, enhanced input, UMG and CommonUI, GAS, multiplayer, Lumen, Nanite, Niagara, native profiling and packaging, with official documentation links and observable finish checks.

- [Game design, fun, progression and monetization](read-my-mind/references/game-design-and-monetization.md)
- [Unreal Engine specialist guide](read-my-mind/references/unreal-engine.md)
- [Agent workflow and GitHub Markdown checklist guide](read-my-mind/references/agent-workflow.md)
- [Prompt-to-result review and preference learning](read-my-mind/references/prompt-review.md)

On supported Codex surfaces, the skill can suggest `/plan` for uncertain projects or `/goal` for sustained work with a verifiable stopping condition. It guides users toward better prompts and tracks substantial tasks with concrete checkboxes. Claude Code uses its own supported planning and task mechanisms. It can help you choose a mode without requiring you to learn the technical command first.

## Personalization and compatibility

Read My Mind uses the host's available conversation context, approved project evidence and relevant memory, subject to the host's controls and your permissions. It weighs explicit corrections and approved results according to their relevance, recency and scope. Old decisions don't grant new permissions to publish, spend, delete or share. When you request a history review, it compares original prompts, actual outputs, corrections and direct approval, recognizes scope-specific acceptance and translates supported patterns into better decisions.

The skill can still work from your current brief and project when saved history is unavailable. It doesn't contain a personal profile or an independent service that collects your chats. Preferences can be saved through supported host memory facilities when you explicitly ask. Cross-project recall depends on the platform and account settings.

The shared `SKILL.md` and supporting files follow the Agent Skills format. Codex installation and skill discovery have been verified. The shared skill layout, metadata, relative references and package size were checked against Claude’s documented Agent Skills format. A live Claude session was unavailable for behavioral testing. Tools, memory and the ability to render or modify a project may vary between Claude Code, Claude web/desktop and Codex.

## Verification and trust

The downloadable skill consists of readable instructions, references, local HTML/CSS/JavaScript gallery examples and image assets. It ships without an executable installer or required runtime dependencies. The visual atlases open local assets. The UI inspector offers an optional click-to-copy phrase.

| Check | Result |
|---|---|
| Skill validation and Codex discovery | Passed |
| Art atlas browser checks | All 20 styles and 60 details passed |
| UI atlas browser checks | All 20 styles and 60 details passed |
| Gallery usability | Desktop/mobile layouts, search, filters, keyboard/dialog behavior and focus checks passed |
| Task forward-tests | [12 synthetic v2.2 cases](docs/V2.2-EVALUATION.md) evaluated through Codex CLI with the staged instructions supplied as context. |
| HUD atlas browser checks | All 15 specimens and 48 illustrated terms loaded; search, filters, details and responsive layouts passed. |
| Technical vocabulary browser checks | 185 individual images, searchable categories, modal inspection and responsive layout validated. |
| Released archive inspection | Passed: 278 files exactly match the ZIP, 417 resolved Markdown links, 253 PNGs and four HTML atlases. |
| Antivirus scan | Three Microsoft Defender custom scans found no threats on 21 December 2026 UTC. See the exact signature and artifact checksums. |

See [Security and verification](docs/SECURITY-VERIFICATION.md) for scope, reproducibility steps, the scan evidence and release checksums. Antivirus findings are point-in-time results. Review the skill instructions and only allow access appropriate to your task.

For the research rationale and evaluation examples, see [Design and evaluation notes](docs/RESEARCH.md) and [v2.2 behavioral evaluation](docs/V2.2-EVALUATION.md). Reusable source files and [brand assets](docs/BRAND.md) are included for inspection.

The browser tests demonstrate atlas interactions; the synthetic behavioral evaluations assess agent responses with staged skill instructions, and do not establish live project implementation outcomes. Results on your real projects depend on available evidence, project tools and the model. The illustrated interfaces and game scenes are reference material.

## Give it a try

```text
Read my mind. I want a clean, professional website for my construction company,
with buttons that feel tactile and a clear way to get a quote.
```

```text
Read my mind. My game needs to feel like an overgrown, industrial world,
with crisp pixel-style graphics and a bubbly but usable HUD.
```

```text
Read my mind. Make this dashboard easier to use and more like the designs
I've approved before.
```

If the skill improves your workflow, star the repository. Useful feedback is a short plain-English prompt, the agent host, what you expected and what actually happened. Keep example project data sanitized when opening an issue.

## License

See [LICENSE](LICENSE) for terms covering the skill and distributed assets.
