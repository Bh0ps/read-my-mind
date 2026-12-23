# Design and evaluation notes

## What changed in v2.3

The [v2.3 evaluation](V2.3-EVALUATION.md) records two implemented test projects, 14 additional scenarios, visual checks, revisions and limits. The starting point included a local continuity update. This release keeps its treatment of corrections, progress, earlier sources and paused work, and applies the same decision process to different people, contexts and media.

| Question | What the evidence can support | How the skill applies it |
|---|---|---|
| Why do unrelated AI interfaces resemble one another? | [Design Theater](https://arxiv.org/abs/2607.22928) reports similarities and functional gaps in a defined set of interfaces. [Microsoft Research on design homogenization](https://www.microsoft.com/en-us/research/publication/interrogating-design-homogenization-in-web-vibe-coding/) describes risks and mitigation approaches. | [Design review](../read-my-mind/references/design-review.md) checks task, structure and behavior. [Eight comparisons](../read-my-mind/references/design-clinic.md) demonstrate why speed belongs in one game and adds noise to another. The velocity example is an editorial case, with no claim about how often it occurs. |
| How can an agent avoid generic writing? | [Doshi and Hauser](https://pmc.ncbi.nlm.nih.gov/articles/PMC11244532/) found a tension between individual and collective outcomes in a short-story experiment. [Liang and colleagues](https://arxiv.org/abs/2304.02819) raise concerns about authorship classifiers. | [Content review](../read-my-mind/references/content-review.md) asks for grounded detail, truthful uncertainty, preserved voice and concrete edits to both replies and deliverables. These examples supply editorial judgments, never an authorship score. |
| What gets lost in a spoken request? | [Four public uploads](../read-my-mind/references/stream-examples.md) provide auto-captioned examples of interruptions, corrections, scope limits and reactions. They cannot establish unseen model inputs or a population-wide ranking of terms. | [Vibe-coding guidance](../read-my-mind/references/vibe-coding.md) keeps late corrections, distinguishes context from commands and assigns ownership when an agent team is requested and available. |
| Why can a game feel slow at an acceptable average FPS? | A single long frame can disappear from a short run's summary statistics. [Platform profiler references](../read-my-mind/references/game-performance.md) point to measurement inside the owning engine. | The lab uses a deliberately constructed 100-frame sequence. The skill requires a representative route, profiling, an isolated change and a repeat on relevant hardware for actual performance claims. |
| When does a generated shot miss the brief? | [T2V-CompBench](https://arxiv.org/abs/2407.14505) studies binding, relationships, motion and count. [VBench-2.0](https://arxiv.org/abs/2503.21755) separates physical, human and other dimensions. | [Shot direction](../read-my-mind/references/ai-video.md) tests required properties independently. The [controlled 3D studies](studio/README.md) let viewers pause around specific events. |
| Does a natural-sounding voice fit the scene? | [A cross-domain study](https://arxiv.org/abs/2606.31729) examines naturalness and appropriateness separately. [Prosody research](https://arxiv.org/abs/2509.19928) studies perceptual variation between readings. | [Voice direction](../read-my-mind/references/ai-voice.md) separates words, timing, acting, mix and consent. Three listening pairs demonstrate why changing punctuation or confirming a transcript alone cannot settle performance. |

Use the [evidence library](../read-my-mind/references/evidence-library.md) to choose further reading and the [media library](../read-my-mind/references/media-references.md) for viewing and listening exercises. The latter links to films and demonstration pages alongside provider guidance, standards and research. References are annotated starting points. Availability changes, and demonstrations often show selected examples. No claim is made that every linked video or audio sample was played in full.

## Original design rationale

Read My Mind addresses a practical problem for novice and experienced builders. People can know what they want a project to look or feel like without knowing the technical vocabulary, implementation methods or most useful specialist skills. A study of beginning programmers found difficulties in expressing intent to coding models and assessing the generated result. [How Beginning Programmers and Code LLMs (Mis)read Each Other](https://arxiv.org/abs/2401.15232)

## Why the skill is structured this way

| Finding | Design response |
| --- | --- |
| The Agent Skills standard supports reusable instructions and optional on-demand resources. | A concise `SKILL.md` routes to focused, local references. [Agent Skills specification](https://agentskills.io/specification) |
| SkillsBench reports improved average performance for curated skills in its benchmark, with focused bundles performing better than exhaustive ones. | Use the smallest relevant subset of expertise and tool guidance. The benchmark is context for the design and does not establish a performance gain for this skill. [SkillsBench](https://arxiv.org/abs/2602.12670) |
| SWE-Skills-Bench found limited aggregate improvement across public software-engineering skills and showed that added guidance can sometimes distract from task requirements. | Prioritize the current brief and actual project constraints. [SWE-Skills-Bench](https://arxiv.org/abs/2603.15401) |
| Expert persona prompting produces varied results across tasks, and irrelevant persona details can hurt performance. | Each professional perspective supplies concrete responsibilities, technical methods, available tool discovery and outcome checks. [Principled Personas](https://aclanthology.org/2025.emnlp-main.1364/), [Playing Pretend](https://arxiv.org/abs/2512.05858) |
| Preference learning from user edits benefits from relevant context, while memory systems can overgeneralize preferences outside their scope. | Weigh directly attributed feedback, recency, relevance and the scope of the decision. Follow the active host's permissions and account/project memory controls. [Learning Latent Preference from User Edits](https://papers.neurips.cc/paper_files/paper/2024/hash/f75744612447126da06767daecce1a84-Abstract-Conference.html), [MemPABench](https://arxiv.org/abs/2610.30485) |

The [40 professional roles](../read-my-mind/references/expert-routing.md), style guides and evidence library lead to documentation from [MDN](https://developer.mozilla.org/), [W3C](https://www.w3.org/WAI/), [Roblox Creator Hub](https://create.roblox.com/docs), [Unity](https://docs.unity3d.com/), [Unreal Engine](https://dev.epicgames.com/documentation/en-us/unreal-engine/), [Godot](https://docs.godotengine.org/) and other tool providers. Use the actual project and engine version when applying an approach.

## Earlier evaluation examples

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

## v2.2 research and refinement

The enhanced instructions reflect the difficulty of translating plain language into technical design. The agent guides the user toward a verifiable outcome and a workflow mode that fits the request. The [agent workflow guide](../read-my-mind/references/agent-workflow.md) is grounded in the [Codex goal cookbook](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex), [Codex developer commands](https://learn.chatgpt.com/docs/developer-commands?surface=app), [Claude commands](https://code.claude.com/docs/en/commands) and [GitHub task list formatting](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax#task-lists).

Focused game research is included in the [game design and monetization guide](../read-my-mind/references/game-design-and-monetization.md), [Unreal Engine guide](../read-my-mind/references/unreal-engine.md), and [game HUD guide](../read-my-mind/references/game-huds.md). The [visual terminology index](../read-my-mind/references/visual-terminology.md) illustrates key concepts across domains, pairing original diagrams with plain-English definitions, use cases and relevant documentation. The [prompt review method](../read-my-mind/references/prompt-review.md) treats preference learning as evidence from phrasing, correction, actual artifact and scoped approval, preserving privacy and current authorization.

The [v2.2 behavioral evaluation](V2.2-EVALUATION.md) reports synthetic intent and mode-selection cases, criteria, observed model responses and limitations. It does not claim a head-to-head performance improvement or comprehensive runtime verification.
