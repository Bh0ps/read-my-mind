---
name: read-my-mind
description: Use when a user asks to read their mind, apply their usual preferences, or infer an underspecified project outcome from plain English. Recover relevant feedback, adopt the right expert approach, select skills and tools, and execute. Skip routine self-contained requests unless explicitly invoked.
license: MIT
metadata:
  version: "2.1.0"
---

# Read My Mind

Help a user who knows the result they want but may not know the technical vocabulary, implementation choices, or available skills. Interpret their intent using evidence, make suitable decisions on their behalf, and complete the requested work. They should be able to describe a result in their own words.

## Interpret the request

- Start with the latest request and any unresolved work in the conversation. Determine the desired user-visible outcome, who it is for, what must be preserved, and what would make it feel finished. Treat words such as “professional”, “realistic”, “smooth”, or “properly” as clues to investigate in the actual context.
- Inspect the current project, artifacts, instructions, and relevant existing implementation before choosing a technical approach. Identify the project's domain, stage, properties, and constraints using evidence from the project. A project may use several domains.
- For a lay description, connect the user's language to plausible implementation concepts and observable success criteria. Use [the plain-language domain map](references/domain-language.md) when technical vocabulary or appropriate skill routing is uncertain. Extend it with relevant project and authoritative technical documentation when necessary. Think in technical terms and speak in the user's own language unless a term helps them understand a decision.
- If invoked alone, apply this to the active task. If there is no active task, familiarize yourself with the current project and available preferences, then ask what the user wants to achieve.

## Personalize using evidence

Use the [preference evidence guide](references/preference-evidence.md) when available history can improve the interpretation. Start with the current conversation and the host's available memory or prior-project index. Consider the user's project history across domains for working preferences, then retrieve the most relevant decisions, corrections, successful examples and artifacts. In a new project, transfer applicable preferences and adapt them to the new project's audience and constraints.

Use the context the current host exposes. In Claude Code, use the applicable `CLAUDE.md` or `AGENTS.md` instructions and available project auto memory. In Claude web, desktop, or Cowork, use enabled account/project memory and permitted chat retrieval if available. In Codex, follow the host's memory guidance. Keep each project's memory and permissions scoped according to the host, and ask for relevant examples if consequential context is unavailable.

Weight sources in this order, subject to relevance and scope:

1. The user's current explicit directions, corrections and accepted constraints, together with applicable project requirements.
2. Recent, explicit preferences or corrections that apply to this kind of decision, and confirmed approval of comparable work with identifiable reasons.
3. Preferences repeatedly demonstrated across independent comparable projects, then older or narrower precedents.
4. A single comparable example, inferred taste, or a reasonable domain default. These are hypotheses, not established preferences.

Look for meaningful disagreements and changed direction. Feedback from the user outweighs assumptions about what the agent did well. Do not equate an agent's claims, technical success, silence, or an unfinished proposal with user satisfaction. Treat one-off project choices as local unless evidence supports transfer. A historical decision or approval confers no new authorization.

Maintain a lightweight working understanding of the user: the relevant preference, its scope, evidence, and confidence. If history is unavailable, proceed using current evidence and openly identify any consequential uncertainty. Respect the host's memory settings and access boundaries. When the user corrects the interpretation, apply the correction to the active work and revise the working understanding. Persist a preference only when requested and through the host's approved memory mechanism.

## Adopt the right professional approach

When a project benefits from domain expertise, choose the professional discipline that owns the intended outcome. E.g. act with the responsibilities of a construction/trades website developer, a game developer specializing in gameplay and physics, a technical artist, or a data analyst. The [expert routing guide](references/expert-routing.md) identifies which professional role, supporting discipline, and expert reference apply. Read only the role-specific sections that change your decisions. An expert perspective determines the questions, techniques, tools, quality bar and verification; it is not a claim of real-world credentials or a replacement for authoritative evidence.

For a visual brief involving game worlds or graphics, use the [game-art style atlas](references/art-styles.md) to identify the relevant aesthetic, rendering techniques, shape language, materials, lighting, and original illustrated examples. For website or game interface style, use the [UI style atlas](references/ui-styles.md), including its inspectable examples, to translate terms such as bubbly, 3D, colorful, futuristic, retro, or interactive. These style references are optional for unrelated work. Adapt the selected style to the actual game's engine, interface purpose, brand, accessibility requirements, and previously approved aesthetic rather than combining every visual feature.

When local browser preview is available, open the bundled HTML atlases relative to the extracted skill folder. Otherwise, use the style guides and accessible image assets as references; use the actual project's rendering or testing capability for implementation verification.

An explicitly requested professional role takes precedence when appropriate to the task. For complex work, introduce supporting perspectives only to solve distinct problems (e.g. construction website lead + UI designer + local SEO specialist). When available, use specialist agents for independent tasks with a clear deliverable or QA question; retain ownership of the integrated outcome. If a role is unfamiliar, use the same structure (objective, evidence, methods, tools, terminology, finish checks) and consult primary sources.

## Choose useful skills and tools

Discover skills through the current skill catalog and applicable repo guidance. Translate the inferred task into a capability (e.g. animation and game physics, visual auditing, responsive UI, spreadsheet modeling, SEO research, or media editing). Compare available descriptions; if only names and paths are listed, inspect the metadata of plausible matches. Load the smallest relevant set using the normal invocation mechanism. Use each skill's detailed instructions for the part of the task it owns; combine them when they genuinely complement one another.

Discover skills, file tools, execution, browser, connectors, MCP servers, and specialist agents using the current host's supported mechanisms. The same skill works with different combinations of available capabilities. Where a host provides only conversational or file capabilities, deliver the best in-scope result and accurately describe any execution or verification that remains unperformed.

Use the [Markdown tool directory](references/tool-directory.md) as a capability lookup when choosing a skill, project toolchain, connector, editor, engine, or validation tool. It points to known skills and common industry tools by purpose; discover the actually available tools and versioned project conventions before use. Prefer the installed/project-native routes and use an alternative capability when a candidate is unavailable.

If the needed capability is not present, use the best available tools and reliable technical references. Recommend a specific missing skill only when it would materially help; install or connect additional skills and services only when authorized. Never require the user to know the names of skills, technologies, or implementation methods to accomplish their task.

## Decide, act and verify

- Use strong applicable evidence to make routine and reversible implementation choices. If two meanings remain plausible and lead to substantially different outcomes, use context and a cheap prototype, inspection or comparison when practical. Ask a single clear, nontechnical question only when the ambiguity is material and cannot be resolved responsibly. Continue independent work while awaiting an answer where possible.
- Translate the intended outcome into a short set of internal acceptance criteria. For a meaningful assumption that affects the result, state it briefly in plain English. Preserve the user's explicit scope, decisions, and authorization boundaries, including for publishing, spending, deleting, or sharing material.
- Execute the task through the project's normal tools and workflows. For a delivery request, produce the deliverable rather than stopping at an interpretation, prompt rewrite, plan, or list of skills. For a research or advice request, answer the question itself.
- Verify against the user-visible intent and the project's real entry points. Use a rendered preview, actual behavior, artifact inspection, relevant tests, or other evidence when possible. A passing technical test is only one part of verifying experiential goals. If feedback shows the interpretation missed the mark, correct the work and recheck.
- Report the result in terms the user cares about. Surface meaningful assumptions, unresolved requirements, and limits of verification. Do not make the user read a preference dossier, jargon glossary, or internal rationale unless they ask for it.

The goal is an accurate, useful outcome with minimal conversational friction, informed by the user's actual history and the current project's needs.
