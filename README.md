<p align="center">
  <img src="docs/images/hero-banner.png" alt="Read My Mind" width="100%">
</p>

<h1 align="center">Read My Mind</h1>
<p align="center"><strong>Tell Codex or Claude what feels wrong, even if you don't know what it's called.</strong></p>
<p align="center">
  <a href="https://github.com/Bh0ps/read-my-mind/releases/latest/download/read-my-mind.zip"><strong>Download the free skill</strong></a> ·
  <a href="#installation">Install</a> ·
  <a href="https://github.com/Bh0ps/read-my-mind/releases/latest/download/design-clinic.html">Try the design clinic</a> ·
  <a href="https://github.com/Bh0ps/read-my-mind/releases/latest/download/production-lab.html">Watch and listen</a> ·
  <a href="docs/SECURITY-VERIFICATION.md">Scan and checksums</a>
</p>

> “Read my mind. I asked for a cozy garden game. Why does my watering can have a speedometer?”

Read My Mind is a free [Agent Skill](https://agentskills.io/) inspired by [xQc's vibe-coding streams](https://www.youtube.com/watch?v=xn62VNS-IsM). It helps your agent work out what you mean, use relevant preferences, choose the right tools and check the result. You can describe a feeling, point at an example or correct yourself halfway through a sentence.

## How it avoids generic AI-generated content

**The agent checks its own answers and the work it produces, even if you never say “less AI”.** This is in the [main instructions](read-my-mind/SKILL.md#prevent-generic-ai-generated-work). You can inspect the [writing and content examples](read-my-mind/references/content-review.md), [design review](read-my-mind/references/design-review.md) and [research behind the checks](read-my-mind/references/evidence-library.md).

[![Before and after. A gardening game replaces irrelevant velocity and position readings with progress beside the plant.](docs/images/garden-detail.jpg)](https://github.com/Bh0ps/read-my-mind/releases/latest/download/design-clinic.html)

In the garden, the player needs to know when to stop watering. If watering is instant, wet soil might be enough. In a rally, speed helps the driver brake. A birdwatcher might want an unobstructed view. **What decision does this display help someone make?**

| If you keep getting… | The agent should… |
|---|---|
| The same floating HUD in every game | Trace each number to a real mechanic, move debugging data out of play and test when cues appear and clear. Preserve captions and access options. |
| A wall of shiny cards on every website | Find the visitor's actual task. Put opening days, service area or the next useful action where people can find it. Test it on a narrow screen. |
| Copy that could describe any business | Use facts the owner supplied, keep their voice and remove invented endorsements, statistics or urgency. |
| Praise, filler or “all done” without proof | Answer the question first. State what changed, which checks ran and what still needs judgment. |
| A melting product, floating camera or announcer voice | Protect the approved details and exact words. Review motion through cuts, direct a specific performance and listen to the finished mix. |

These are quality checks. Visual patterns and turns of phrase cannot establish who made something. A requested neon HUD, maximalist layout, regional expression or deliberately synthetic voice still belongs.

**[Download the interactive design clinic](https://github.com/Bh0ps/read-my-mind/releases/latest/download/design-clinic.html)** for eight side-by-side comparisons, zoomed details and a working watering exercise. Try stopping halfway and switching plants.

<details>
<summary>Compare a rally cockpit and a trades website</summary>

![Rally game comparison preserving useful driving information](docs/images/rally-comparison.jpg)

![Trades website comparison using a visitor’s decision and a clear next step](docs/images/joinery-comparison.jpg)

[Read the decisions and checks](read-my-mind/references/design-clinic.md)

</details>

## The vibe-coding origin story

<p align="center">
  <img src="docs/images/vibe-coding-inspiration.png" alt="Illustrated parody of xQc yelling at a confused coding assistant" width="440">
  <br><em>“Do the code thing.”</em>
</p>

[This xQc Short](https://www.youtube.com/shorts/gzNIu1_665w) captures the idea. Sometimes you know exactly how you want the game to feel and have absolutely no interest in learning the name of the thing that makes it happen.

The [eight timestamped examples](read-my-mind/references/stream-examples.md) use public captions from four uploads. One correction changes when a countdown cue should fire. Another request doubles the size of buildings while reducing their number, which can still make the town more crowded. The guide shows what to preserve, what to clarify and what to test. Captions can mishear speech, and thinking aloud can include jokes and chat suggestions.

The [vibe-coding glossary](read-my-mind/references/vibe-coding.md) covers “cook”, “one-shot”, “swarm”, “send it”, “roll back” and other shorthand. Swarming a bug, swarming bees and a machine struggling under load call for different responses. If you request several agents, it covers separate responsibilities, shared dimensions, one person integrating the work and a final check. The host still controls which tools are available.

*Independent community project. The illustration is original AI-generated parody. No affiliation or endorsement is implied.*

## Installation

1. **[Download read-my-mind.zip](https://github.com/Bh0ps/read-my-mind/releases/latest/download/read-my-mind.zip)** from the [latest release](https://github.com/Bh0ps/read-my-mind/releases/latest). GitHub’s source archive contains the entire repository.
2. For a local install, extract the `read-my-mind` folder to **one** location below. For Claude's upload interface, use the ZIP directly.
3. Check that `SKILL.md` sits immediately inside `read-my-mind`. Reload your skills or start a fresh session if needed. When upgrading, save local edits before replacing the old skill folder.

| Host | Personal installation | In one project | Explicit invocation |
|---|---|---|---|
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `~/.agents/skills/read-my-mind/` | `.agents/skills/read-my-mind/` | `$read-my-mind` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/read-my-mind/` | `.claude/skills/read-my-mind/` | `/read-my-mind` |

On Windows, `~` means your home folder. You can also ask the agent to “use Read My Mind”. Automatic activation depends on the host.

**Claude web and desktop** support custom skills on eligible accounts. Enable the required capabilities, then choose **Plugins → Add → Upload plugin**. If your sidebar has **Customize**, use **Customize → Skills → + → Create skill → Upload a skill**. [Claude’s setup guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude) describes account and organization settings.

<details>
<summary>Optional installation with the Vercel skills CLI</summary>

The third-party [skills CLI](https://github.com/vercel-labs/skills) runs through Node.js. Review the tool before using it. Choose the command for your host. Add `-g` for a personal install.

```sh
# Codex
npx skills add Bh0ps/read-my-mind --skill read-my-mind -a codex

# Claude Code
npx skills add Bh0ps/read-my-mind --skill read-my-mind -a claude-code
```

</details>

## Try it in your project

```text
Read my mind. People keep turning up at my shop on the wrong day.
Fix the page. Most of them use their phones.
```

```text
Read my mind. It only lags the first time the fireworks go off.
Keep the festival look and find out why.
```

```text
Read my mind. Same narrator and every single word. Talk like you're
beside one friend. Let me hear the tricky line before doing the whole chapter.
```

### What the agent can learn about you

It starts with your request, the current project and corrections. It can use [relevant earlier approvals](read-my-mind/references/preference-evidence.md) when your host makes them available. “I like that one because I can read it outside” is better evidence than an old unreviewed draft. A preference for one client stays with that client.

It works on the first day with no history. Installing the skill gives it **no new access to other chats, projects or accounts**. It does not collect a profile or upload your prompts. You can explicitly ask for a [private prompt-to-result review](read-my-mind/references/prompt-review.md) using the history you choose to make available. Approval of a design never authorizes spending or publishing.

For larger projects, the [workflow guide](read-my-mind/references/agent-workflow.md) covers GitHub Markdown checklists, resuming after a break and when to suggest `/plan` or a bounded `/goal` on supported hosts. A simple question should still get a simple answer.

## AI video and voice

[![Production lab with a striped ball about to pass behind a teal arch and buttons to inspect the shot frame by frame](docs/images/production-lab.jpg)](https://github.com/Bh0ps/read-my-mind/releases/latest/download/production-lab.html)

**[Download the offline production lab](https://github.com/Bh0ps/read-my-mind/releases/latest/download/production-lab.html)** · [Direct a shot](read-my-mind/references/ai-video.md) · [Direct a voice](read-my-mind/references/ai-voice.md) · [Film and audio references](read-my-mind/references/media-references.md)

- **Motion.** Step through three original silent 1080p Blender studies. Watch a striped ball pass behind an arch, compare reflections on a glazed cup and inspect the first contact of a bouncing ball. Use the same checks to review generated footage.
- **Voice.** Listen to six synthetic Kokoro takes. Compare casting, an editable warning and two readings that differ only in punctuation. Both readings can match a transcript and still miss the intended emotion.
- **Game performance.** Change a single slow frame and see how a game averaging 68 FPS can still hitch.
- **Art details.** Inspect six full-resolution pairs covering visual continuity, sound direction, level scale, particle effects, shared asset design and writing for a business.

The lab is a separate download. The skill includes the production guides and a [library of 62 external links](read-my-mind/references/media-references.md) to films, demonstrations, listening studies, documentation and research. It can guide tools available in your project. It includes no model weights, paid credits or voices cloned from a reference. Natural quality depends on the brief and the take. Preserve consent, required disclosures and provenance. No detector result is promised.

<details>
<summary>Preview the listening room, frame-time explorer and art studies</summary>

![Matched train-line voice takes with transcripts and durations](docs/images/voice-studies.jpg)

![Frame-time chart with a single 80 millisecond frame](docs/images/frame-time.jpg)

![Full-resolution station continuity study](docs/images/field-notes-preview.jpg)

[Media sources and individual files](docs/studio/README.md)

</details>

## In-game interfaces

[![In-game menu examples](docs/images/game-menus.jpg)](https://github.com/Bh0ps/read-my-mind/releases/latest/download/game-hud-atlas.html)

[Download the HUD atlas](https://github.com/Bh0ps/read-my-mind/releases/latest/download/game-hud-atlas.html). Open any of 16 scenes and select **Open in-game UI**. Turn the rally pace book, slot a wing to preview a jump, move the reference bug on a flight instrument or listen at the lock. Compare with Scene and use Reset to start over. The illustrations are fictional stills with interactive overlays. Use the arrows to cycle through every game.

## Website examples

[![Website examples covering a builder’s project index, coffee configurator and booking calendar](docs/images/website-examples.jpg)](https://github.com/Bh0ps/read-my-mind/releases/latest/download/ui-style-atlas.html)

Choose **Web & apps → Open website** to explore eight responsive pages offline. Compare workspace photos, build a coffee order, save a two-night lineup or calculate a team bill. No orders, bookings or payments leave the browser.

For the simplified breakdown, open **Web & apps → Inspect** in the [UI atlas](https://github.com/Bh0ps/read-my-mind/releases/latest/download/ui-style-atlas.html). In the first eight examples, use the button below the preview to change the project, pack size, appointment, map selection, code language, festival day, billing period or restaurant service. Zoom in on any of three details before and after the change. These are simulated states using fictional information.

[See all eight briefs and implementation checks](read-my-mind/references/ui-styles.md#worked-website-examples) · [Preview the inspector](docs/images/website-inspector.jpg)

## Visual atlases

These five offline HTML tools are included in the skill. The links download self-contained copies you can open directly in a modern browser. No sign-in, server or installation is required to browse them.

| Download | Explore | Read the agent guide |
|---|---|---|
| [Design clinic](https://github.com/Bh0ps/read-my-mind/releases/latest/download/design-clinic.html) | Eight before-and-after comparisons and a playable interaction | [Design decisions](read-my-mind/references/design-clinic.md) |
| [Game HUD atlas](https://github.com/Bh0ps/read-my-mind/releases/latest/download/game-hud-atlas.html) | 16 complete scenes and 48 illustrated terms, including a quiet view without permanent instruments | [HUD decisions](read-my-mind/references/game-huds.md) |
| [Game art atlas](https://github.com/Bh0ps/read-my-mind/releases/latest/download/game-art-style-atlas.html) | 20 styles and 60 details, including steampunk, pixel art and cel shading | [World art](read-my-mind/references/art-styles.md) |
| [Website and game UI atlas](https://github.com/Bh0ps/read-my-mind/releases/latest/download/ui-style-atlas.html) | 28 examples with 84 details across 19 web and nine game interfaces | [Interface styles](read-my-mind/references/ui-styles.md) |
| [Illustrated terminology](https://github.com/Bh0ps/read-my-mind/releases/latest/download/visual-terminology-atlas.html) | 185 diagrams for engines, design, software, business and production | [Vocabulary index](read-my-mind/references/visual-terminology.md) |

![Gallery of game HUD styles with different instruments and player needs](docs/images/hud-styles-desktop.png)

<details>
<summary>Inspect the art, UI, HUD and vocabulary tools</summary>

![Game art gallery](docs/images/art-gallery-desktop.png)

![Steampunk detail viewer](docs/images/art-detail-desktop.png)

![Web and game interface gallery](docs/images/ui-gallery-desktop.png)

![Interface detail inspector](docs/images/ui-detail-desktop.png)

![Illustrated HUD terms](docs/images/hud-glossary-desktop.png)

![Illustrated vocabulary gallery](docs/images/visual-terms-gallery-desktop.png)

![Technical vocabulary detail](docs/images/visual-terms-inspector-desktop.png)

</details>

<details>
<summary>Explore all five original game-art reference boards</summary>

#### Worldbuilding aesthetics

![Steampunk, dieselpunk, solarpunk and cyberpunk with four original environment concepts and material close-ups](read-my-mind/assets/art-styles/board-01.png)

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

## Specialist guides

The 30 reference guides contain over 500 distinct external links, from technical documentation and research to worked examples and time-stamped clips. The skill consults them selectively.

The [40 professional roles](read-my-mind/references/expert-routing.md) explain what to inspect, which technical terms matter and how to check the work. The core instructions direct the agent to open only relevant material. A role supplies professional methods without claiming credentials.

| What you're working on | Useful starting points |
|---|---|
| Games | [Gameplay and engineering](read-my-mind/references/experts/games.md), [fun, progression and ethical monetization](read-my-mind/references/game-design-and-monetization.md), [Unreal Engine](read-my-mind/references/unreal-engine.md), [optimization](read-my-mind/references/game-performance.md) |
| Websites or products | [Trades sites, product design and local search](read-my-mind/references/experts/web.md), [software and testing](read-my-mind/references/experts/software.md) |
| Writing and creative work | [Art, video and audio](read-my-mind/references/experts/creative.md), [copy and editing](read-my-mind/references/content-review.md) |
| A business or community | [Operations and data](read-my-mind/references/experts/business-data.md), [accessibility, service design, localization and support](read-my-mind/references/experts/services.md) |
| Learning or making things | [Teaching, documentation, fabrication and CAD](read-my-mind/references/experts/physical-learning.md), [different audiences and contexts](read-my-mind/references/people-and-context.md) |

[Everyday vocabulary](read-my-mind/references/domain-language.md) · [Tool directory](read-my-mind/references/tool-directory.md) · [Evidence library](read-my-mind/references/evidence-library.md) · [Research notes](docs/RESEARCH.md)

## Verification and trust

The ZIP contains readable instructions, a license, YAML, pictures and local HTML with inline JavaScript. No executable installer or required runtime dependencies. The optional copy button in the UI inspector copies a visible phrase. Review [the main instructions](read-my-mind/SKILL.md) and your host’s tool permissions before installing.

- [Release verification and Microsoft Defender scan](docs/SECURITY-VERIFICATION.md) · [SHA-256 checksums](https://github.com/Bh0ps/read-my-mind/releases/latest/download/SHA256SUMS.txt). A clean scan is a point-in-time result.
- [v2.3 evaluation](docs/V2.3-EVALUATION.md) includes two implemented fixtures, 14 other scenarios, browser checks, corrections and limitations. The package was checked against the Agent Skills format. Live Claude behavior remains unverified.
- [Source and brand assets](docs/BRAND.md) · [MIT license](LICENSE). Linked third-party examples retain their own terms.

If you try it, a useful issue includes a short sanitized request, your host, what you expected and what actually happened. Leave out personal material, secrets and private project files.
