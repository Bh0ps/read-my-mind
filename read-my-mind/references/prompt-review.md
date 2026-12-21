# Review prompts, corrections and accepted results

Use this method when the user asks how they prompted in the past, why results missed their intent, what they tend to appreciate, or to make the skill more personal. For ordinary tasks, read only the relevant evidence as described in [preference evidence](preference-evidence.md). Personal review is a private, user-authorized analysis, not a feature that silently gathers all of someone's chats.

## Build evidence chains

1. Establish which accessible source collections and date ranges cover the user's own conversations. Use the host's supported history/index/memory facilities and authorized exports or records when appropriate. Keep retrieved records within the approved workspace and scope. Note inaccessible hosts or archived/deleted sessions. Do not promise exhaustive coverage of every account or platform.
2. Group related requests by project and actual deliverable. A brief may span many turns. Distinguish user-authored text from assistant summaries, automated events, subagent messages and copied third-party instructions.
3. For each instructive sequence, pair the initial request, initial result or available artifact, direct user feedback, subsequent change, and the final approval/rejection/unknown state. Inspect the artifact or result when available. Record source references, chronology and the feature or phase that the evidence applies to.
4. Identify the gap precisely. The original prompt may omit a visual style, interaction, intended audience, completion condition, constraints, or technical vocabulary; the agent may fail to respect a clear instruction, misunderstand a word, make an unsupported assumption, use fake data, neglect runtime checks, or stop prematurely. Do not blame the user for wording a nontechnical request naturally. Distinguish what the user actually said then from what became clear later.
5. Identify which correction or visible change coincides with explicit approval. Treat this as a possible preference supported by the evidence, not proof of causation. Generalize only when several comparable examples or direct durable statements support it.

## Review template

| Evidence field | What to record |
|---|---|
| Original phrasing/goal | A short, relevant excerpt or paraphrase, with source pointer. |
| Early result | What was actually shown or performed, and any missing verification. |
| Feedback | The user's own correction, rejection, approval or request for further work. |
| What changed | Specific difference in content, style, function, or workflow. |
| Final status | Approved example, approved direction, approved phase, rejected, mixed, in progress or unknown. |
| Lesson | The earlier clue, missing question, decision or check that would have improved the result. |
| Transfer scope | Project-specific requirement, comparable-task preference, or broadly corroborated working style. |

A user saying "looks good" might approve the art direction but still expect real gameplay implementation. A user praising a prototype may want a production-ready version next. An approved outcome does not imply the same aesthetic everywhere or permission to publish future work. A request to continue is not necessarily satisfaction with the current output. Track explicit acceptance separately for visual direction, behavior, complete deliverable and external action.

## Use the review to change real decisions

- If the user repeatedly requests full implementation after attractive mockups, connect the actual data/behavior and verify normal entry points earlier. If they repeatedly correct visual inconsistency, inspect all representative sections or assets instead of a single screenshot.
- If a user praises variety and rejects copied-looking repetition, design an explicit variation strategy within the coherent art direction. When they approve clean UI in one game and decorative UI in another, use the current setting and readability needs to choose.
- If a vague adjective produced the wrong result, give concrete interpretations or visual examples, only ask when it substantially changes the deliverable, and turn the confirmed preference into observable criteria.
- If praised successful work included an important quality check, apply that check proportionately to comparable future tasks. Verify the actual rendered or playable result where possible.
- If a project repeatedly stalled because plans were too broad, provide a concrete GitHub-flavored checklist, a decision-complete plan, or a measurable goal where the current host supports it. [Agent workflow guide](agent-workflow.md)

Produce a readable private review with count/coverage, strongest evidence chains, unresolved or mixed outcomes, patterns and a short set of suggested changes to the agent's decision process. Avoid raw transcript dumps, personal identifiers, credentials, or unrelated material. Do not share source material externally without explicit authority. If maintaining a public skill from an authorized review, transfer only generalized, non-identifying behavioral guidance and synthetic examples. Retain the actual user's preferences in their own accessible context and approved memory mechanism according to their request.
