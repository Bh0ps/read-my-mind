# Design and evaluation notes

Read My Mind addresses a practical problem for novice and experienced builders. People can know what they want a project to look or feel like without knowing the technical vocabulary, implementation methods or most useful specialist skills. A study of beginning programmers found difficulties in expressing intent to coding models and assessing the generated result. [How Beginning Programmers and Code LLMs (Mis)read Each Other](https://arxiv.org/abs/2401.15232)

## Why the skill is structured this way

| Finding | Design response |
| --- | --- |
| The Agent Skills standard supports reusable instructions and optional on-demand resources. | A concise `SKILL.md` routes to focused, local references. [Agent Skills specification](https://agentskills.io/specification) |
| SkillsBench reports improved average performance for curated skills in its benchmark, with focused bundles performing better than exhaustive ones. | Use the smallest relevant subset of expertise and tool guidance. The benchmark is context for the design and does not establish a performance gain for this skill. [SkillsBench](https://arxiv.org/abs/2602.12670) |
| SWE-Skills-Bench found limited aggregate improvement across public software-engineering skills and showed that added guidance can sometimes distract from task requirements. | Prioritize the current brief and actual project constraints. [SWE-Skills-Bench](https://arxiv.org/abs/2603.15401) |
| Expert persona prompting produces varied results across tasks, and irrelevant persona details can hurt performance. | Each professional perspective supplies concrete responsibilities, technical methods, available tool discovery and outcome checks. [Principled Personas](https://aclanthology.org/2025.emnlp-main.1364/), [Playing Pretend](https://arxiv.org/abs/2512.05858) |
| Preference learning from user edits benefits from relevant context, while memory systems can overgeneralize preferences outside their scope. | Weigh directly attributed feedback, recency, relevance and the scope of the decision. Follow the active host's permissions and account/project memory controls. [Learning Latent Preference from User Edits](https://papers.neurips.cc/paper_files/paper/2024/hash/f75744612447126da06767daecce1a84-Abstract-Conference.html), [MemPABench](https://arxiv.org/abs/2610.30485) |

Official professional documentation is linked from the 30 expert role cards and the style guides, including [MDN](https://developer.mozilla.org/), [W3C accessibility](https://www.w3.org/WAI/), [Roblox Creator Hub](https://create.roblox.com/docs), [Unity](https://docs.unity3d.com/), [Unreal Engine](https://dev.epicgames.com/documentation/en-us/unreal-engine/), [Godot](https://docs.godotengine.org/), and relevant data, design, commerce and creative tool documentation. Use the actual project and engine version when applying an approach.

## What was evaluated

The functional tests below used synthetic projects and simulated user feedback. They show observable behavior for those tasks; they do not establish an overall success rate or measured benefit against a no-skill baseline.

| Example prompt | Delivered result and checks |
| --- | --- |
| “The site's cheap-looking and a mess on my phone.” | A local trades website redesign, visually checked on eight Chromium viewport sizes. Verified responsive width, navigation, touch targets, keyboard focus and example text contrast. |
| “It feels like a bar of soap when I'm trying to turn.” | A toy deterministic driving model with improved sideways-grip response and restart behavior; numerical checks at 30, 60 and 120 Hz. Playable-engine driving feel was outside this fixture. |
| “I want to know whether I'm making anything each month.” | A formula-based editable money tracker verified against source transactions and rerun with additional rows and a year rollover. Native Excel device testing was unavailable. |
| “A proper construction website, soft 3D clickable boxes, easy to request a job.” | A fictional construction-site fixture with restrained clay-style UI, verified responsive layouts at four sizes, keyboard and mouse expansion, navigation and enquiry link templates. No real email or publication was involved. |
| “Steampunk, crisp pixel graphics and a bubbly 3D HUD.” | An original fictional Roblox art-direction brief combining an environment aesthetic, stylized 3D with pixel accents, and a readable tactile HUD. A local UI concept and contrast were verified. Engine performance was outside the fixture. |

Both atlases were tested in Chromium: 20 artwork scenes and all 60 artwork details; 20 UI specimens and all 60 component detail views; search, category filtering, zoom or feature inspection, responsive layouts, and dialog/keyboard focus checks. Artwork and UI specimens are visually illustrative and original; actual game-engine output and production functionality depend on implementation.

The final portable archive follows the [Agent Skills specification](https://agentskills.io/specification) and the official [Codex skill documentation](https://learn.chatgpt.com/docs/build-skills), [Claude Code skills documentation](https://code.claude.com/docs/en/skills) and [Claude custom skill packaging documentation](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills). Codex discovery was verified. Claude file layout and packaging were verified against the documented format; a live Claude behavioral run was unavailable.

See [Security and verification](SECURITY-VERIFICATION.md) for the actual release-scoped static and antivirus checks.
