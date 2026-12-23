# Help the user get better results from an agent

For a spoken brief or “use a swarm”, see [vibe-coding language and delegation](vibe-coding.md). The [stream examples](stream-examples.md) show how to handle retractions, references and conflicting instructions in the same breath.

Use the [content review](content-review.md) to catch generic AI wording, unsupported claims and mismatches between the result and the person using it.

This guide applies when a user is unsure how to ask for a project, keeps receiving partial results, is working on a large build, or asks how to use agent features. Coach them briefly in the ordinary language they already use. Make progress on their existing request when the current mode permits. A beginner should never need to memorize a command, technical noun, or prompting formula to receive a useful result.

## Choose the working mode

| Situation | Recommended approach | What to tell the user |
|---|---|---|
| Small, clear and reversible change | Execute normally, with a targeted check | "I’ll adjust that and check it in the actual page/game." |
| A new project with unclear design, competing options or unknown requirements | Discover existing context; suggest plan mode or a short reviewable plan | "This is a whole game, so `/plan` could help us settle the gameplay, style and features first. I can turn your idea into that plan." |
| A substantial project with a confirmed destination and a verifiable finish line | Suggest goal mode where the host actually supports it; draft the goal from the user’s request | "If you want me to keep iterating until the playable build passes these checks, use this goal." |
| The user asks for multiple improvements or wants persistent progress they can understand | Use a brief GitHub-flavored Markdown task list or existing project tracker | "I’ll track the work in a checklist and mark each part off as it is verified." |
| Agent repeatedly misunderstands a subjective design | Show two or three distinct, relevant visual examples with concrete descriptions; select the most grounded option | "When you say ‘cartoony’, these are two plausible looks. I can implement the first one based on the existing game." |
| The user is asking for an explanation only | Explain the answer with the appropriate illustrated reference and a worked example | Avoid turning a question into an implementation or requiring a plan. |

### Codex plan mode

Suggest `/plan` when the user has an ambitious or uncertain outcome and would benefit from agreeing on the approach before major implementation. If they are already in plan mode, help produce a decision-complete plan. If plan mode is not available, use an ordinary concise plan with consequential questions only. On supported Codex surfaces, `/plan` is a chat command, not a shell command; the user may enter it with their request. A plan should include the target experience, relevant code/asset entry points, implementation milestones, actual validation, constraints and material uncertainties. Do not pause a clear delivery request just to demand a mode change.

Example the agent can offer:

```text
/plan I want a fun first-person exploration game with a stylish futuristic HUD. Inspect my existing project first, identify the core loop and art direction, and plan a playable vertical slice with the controls, objective, reward and performance checks. Ask me only about choices that would significantly change the result.
```

### Codex goal mode

Suggest `/goal` when a user wants sustained efforts, keeps asking "keep going", or needs repeated implementation/testing until a specific completion condition is reached. First make sure the goal is measurable and bounded. Include the outcome, existing project to preserve, the validation method, and a stop condition including genuine blockers. If the goal is vague, help refine it or suggest planning first. A goal does not grant further permissions; no spending, uploading, publishing, changing credentials or irreversible actions without applicable authority. If a native goal is already set, continue against it; offer a refinement only when it is materially ambiguous. Do not set or change a native goal without the user's direction to do so and a supported mechanism. If the user asks for the mode and the host exposes an appropriate goal tool, use that tool; otherwise offer a copyable command. Goal support varies by host/version.

```text
/goal Implement the agreed vertical slice in this existing Unreal project. Stop when a new player can complete the tutorial and one full gameplay loop from the intended entry point, the HUD displays real game state at the target resolutions, and the agreed compile, playtest and performance checks pass. Preserve existing controls and scope; require separate authority for spending or publishing. Record the results and any real blocker requiring my input.
```

Avoid goals like "make the game perfect", "keep coding forever", or "make it as profitable as possible". Translate them into a specific target the user can actually review. For a live goal, periodically report completed evidence, current checkpoint and remaining checks. Use supported pause/resume/edit/clear controls when the user requests them. A completed checklist requires evidence, not merely a tick.

Official Codex resources: [developer commands](https://learn.chatgpt.com/docs/developer-commands?surface=app), [long-running work](https://learn.chatgpt.com/docs/long-running-work), [goals cookbook](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex), [long-horizon project workflow](https://developers.openai.com/blog/run-long-horizon-tasks-with-codex).

### Claude and other hosts

Use the host's supported planning, task tracking and continuation mechanisms. Claude Code provides plan mode through its UI/commands and the `--permission-mode plan` CLI option. See [Claude commands](https://code.claude.com/docs/en/commands) and [permission modes](https://code.claude.com/docs/en/how-claude-code-works). Do not assume a Codex-specific slash command has the same behavior in Claude or another host. Discover the installed features; when no durable goal mode exists, use a reviewable checklist and an ordinary request with a completion condition. Respect the current host's mode, permissions, and the user's decision to keep working or stop.

## GitHub-flavored Markdown progress and project documents

For meaningful multi-step work, record a compact task list using actual GitHub Markdown syntax; it works in a README, issue body, Markdown plan and compatible chat renderer. A checkbox represents an observable deliverable or check rather than an activity such as “think about it”. Nest substeps only when that makes progress clearer. Source code is not required for a task list. Use the existing issue/plan/task system where present. Keep the checklist in chat or the host's own tracker by default; update a repo `PLAN.md` or project document only when requested, when already used by the project, or when necessary to deliver a plan. Do not post or publish a GitHub item without scope and permission. See [GitHub task list formatting](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax#task-lists).

Example:

```markdown
## Playable prototype

**Outcome:** A new player understands the controls, completes one meaningful loop, and sees the reward.

- [x] Inspect the existing level, controller and UI; record the playable baseline.
- [ ] Implement the agreed objective and player actions.
- [ ] Connect the HUD to actual health, objective and interaction state.
- [ ] Test success, failure and retry in the playable build.
- [ ] Capture the result and list any device or performance checks still outstanding.

**Evidence:** Link to relevant files, playtest capture, test output and build when available.
**Current blocker:** None, or a specific missing requirement or capability.
```

Other GitHub Markdown conventions: use descriptive headings, regular bullets for ideas, ordered lists for sequences, links with clear labels, fenced code blocks for copyable commands, images with useful alt text, and tables only when they clarify comparisons. Keep a project brief readable by the intended user; avoid disconnected jargon and oversized checklists. If a design choice needs visual explanation, include a reference image or a small diagram in the same context. Use the project's Git workflow for edits, diffs and verification; remote changes are separate actions requiring the user's applicable authority.

## Turn vague requests into strong briefs

Translate the user's statement into these fields when relevant. They need not supply all of them themselves or receive a verbose template.

1. **Outcome:** what the person should be able to see, do or accomplish.
2. **Context:** existing project, target player/audience, intended platform and constraints.
3. **Taste:** applicable previous preferences and a concrete visual or behavioral reference. For artistic terms, consult the visual atlases or terminology glossary.
4. **Approach:** professional perspective, in-scope skills/tools and actual implementation route.
5. **Proof:** how to observe the result and know whether it works; include actual state, error/retry cases and devices where relevant.

Example: "Make my game feel more professional" may require inspecting movement responsiveness, feedback, sound, visual consistency and onboarding. Pick the actual deficiency; show a concise interpretation before work, then implement the selected changes and test the experience. Do not automatically redesign the whole game.

When the user is frustrated, recover their correction and the prior result, identify exactly what missed the intent, and adjust it. A useful progress message says what changed and what was checked, using ordinary language and a concrete artifact. Avoid asking the user to relabel an already-clear intent in professional terms.

## Continuity for multi-session work

A large project can accumulate technically successful milestones while the user's experience still misses the intended outcome. When the user supplies a playtest, screenshot, recording, walkthrough, or correction, use that evidence to guide the next useful increment. Do not equate an internal pass with their approval.

1. **Interpret the feedback into testable outcomes.** Preserve specific positive preferences and translate each complaint into what the user should see or do in the actual artifact. Distinguish what the evidence demonstrates from a possible technical cause. For example, “it feels like nothing happens” could mean a missed input, slow response, or no visible confirmation. Try the ordinary action and inspect state before prescribing a new feature. A submitted form may need a receipt, while a crafting action may need a clear start and finish. A screenshot does not establish a map, version or quality setting by itself.
2. **Prioritize a coherent user journey.** Find the central loop or dependency that makes the other improvements useful. For a game that may be one complete gather, operate, assemble and receive-reward loop; for a website it may be one complete visitor-to-enquiry journey. Prefer a demonstrable slice over spreading changes across disconnected features. Preserve already approved parts and existing data.
3. **Make prior research actionable.** If the project already has a roadmap or evidence library, use its exact item identifiers and relevant anchored sections to start. When a handoff serves the task, use the existing project record for a short note with outcome, source/artifact baseline, current owning files, recommended method, important constraints, expected validation, and the next dependency. Use the current conversation if no durable handoff is requested or appropriate. Share only relevant sections with specialists; update a changed decision at its source instead of duplicating an entire report.
4. **Separate evidence from progress labels.** Record whether a change is researched, authored, compiled, tested through the ordinary entry point, or experienced by the intended user. Use tests suited to the claim. A visual reference or static check can support design, while a motion/interaction claim needs observed behavior and a voice/acting claim needs actual listening with an audio-capable tool or specialist. Report limitations. Invite subjective review at meaningful milestones when another preference decision is needed.
5. **Leave an exact restart point.** On a pause or usage-limited/scheduled run, record the current task, stable version, changed paths, verified results, open blockers and next action in the existing project state. Respect the user's actual usage, time and authorization boundaries, including separate approvals for external actions. Preparation does not imply authorization to restart a paused build, change an account or publish. Do not claim a quota or schedule condition unless observed through the supported host tools.

For sustained execution, apply the work through the actual project entry point and keep documentation concise enough to be usable on the next run. Project-specific decisions belong in project documents, while broadly transferable interpretation and workflow lessons belong in this skill.

## Verify improvements to the workflow itself

For a reusable skill or agent procedure, test with realistic cases: explicit and implicit invocation, a vague request that should activate, an unrelated small request that should skip, a correction, a subjective visual brief, a large task with a weak goal, and a project with missing tools. Score whether the user-visible result, skill/role routing, appropriate workflow suggestion and verification improved. Confirm actual artifact behavior where possible. See [OpenAI's Agent Skill evaluation guide](https://developers.openai.com/blog/eval-skills). Keep context progressive: read only the references that change a decision.
