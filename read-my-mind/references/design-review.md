# When someone says “this looks AI”

Treat the complaint as feedback about the work. Appearance cannot tell you who made it. Never score a person's authorship, try to beat a detector or flatten a distinctive voice. Look for a mismatch between the intended experience and the choices on the page, in the game or in the output.

[Compare the same briefs before and after](design-clinic.md) · [HUD field guide](game-huds.md) · [Sources by question](evidence-library.md)

Apply these checks while drafting new work as well as when repairing it. For the words, agent replies, images, media, analysis and code, use [the content review](content-review.md).

## A quick pass that can change the result

1. **Name the moment.** In one sentence identify the person, the task, the real information available and the intended feeling. “A first-time visitor with a sticking sash needs to know whether this firm repairs it locally” is enough.
2. **Inspect the actual result.** Reproduce the complaint. Identify what draws the eye first, what the person tries next, where they hesitate and which action or information is missing. Compare against an accepted example or an adjacent screen. Preserve the parts they like.
3. **Run a substitution test.** Imagine swapping the logo, game genre, product or client's name. Which pieces still make exactly the same claims? A familiar back button can travel. A promise, play mechanic, instrument, hero image or chart needs a reason here.
4. **Try hiding one suspect layer.** Does a decision get harder, an accessible alternative vanish, or the intended mood weaken? Keep or improve useful layers. Move occasional detail to its moment of use. Remove an unsupported addition. Compare on the same content and viewport.
5. **Test a real transition.** Follow the important action through success and a likely failure. Ensure the feedback changes with the underlying state. Verify in context. A prettier static screen cannot establish responsiveness, reliability or fun.

Use the smallest repair that changes the experience. If two directions remain credible, compare different structures on the same brief, such as a product photograph with inline options versus a comparison table. Two palettes on the same generic layout settle only a color question.

## Game HUD and game feel

These are diagnostic examples. Check the actual rules of the game before choosing any response.

| Symptom worth checking | What to do instead | Keep it when… |
|---|---|---|
| Velocity, coordinates, frame time, seed or build number in every corner | Separate developer inspection from player information. Bind a unit and a real source only if a player can act on it. | Braking, docking, a speedrun route, navigation or an explicitly requested diagnostic overlay depends on it. |
| Health, stamina, XP and a crosshair appear in a game without damage, exertion, levels or aim | Trace each element to a mechanic. Remove orphan displays. Confirm whether the useful cue belongs on the object, controller or screen. | The mechanic actually affects the next decision or an aim point helps orientation. |
| The same compass, objective pill, neon corners and bottom hotbar appear in unrelated genres | Begin with the playfield, hand position, camera and attentional demands. Place only immediate cues around protected sightlines. Use art direction from that world. | A familiar arrangement improves learned controls or simultaneous monitoring. |
| A score, progress ring or countdown changes independently of play | Connect it to the authoritative event. Define unknown, paused, interrupted and complete. Prevent duplicate completion on retry. | Progress is meaningful and the representation is truthful. Indicate uncertainty honestly. |
| A minimap, arrow, distance, floating name and tutorial all point to the only door | Keep one usable route signal or let the scene teach it. Offer navigation assistance and replayable hints. | Distinct cues serve different sensory needs, a complex layout or a user-selected guidance setting. |
| A first-launch modal explains the whole loop before the first action | Teach the smallest safe action in context. Let players reopen help. Test with a newcomer who has never seen the controls. | Setup, consent, accessibility, rules or a deliberate narrative opening must precede play. |
| A reward burst for every tap, an upgrade with no tradeoff, a streak unrelated to mastery | Check that the player understands cause and effect and can make a meaningful next choice. Reserve celebration for a change that matters. | It is the agreed fantasy, a useful learning cue or essential feedback. Include a lower-intensity option. |
| Everything shakes, floats, pulses or glows continuously | Use a resting state. Assign motion to a specific event and stop it. Keep warnings legible without motion or reliance on hue. | Motion is gameplay, rhythm or atmosphere. Test reduced motion, readability and input timing. |
| A “minimal” redesign hides subtitles, interaction range or warnings | Preserve player-selected access settings. Provide discoverable labels, cue alternatives, adjustable persistence and a clear way to restore information. | A clean view was chosen and the player retains controls and alternatives. |
| Keyboard letters stay on screen during touch or controller play | Use actual bindings and current device, including remaps. Treat a press, hold and toggle distinctly. Check hot swapping. | The label genuinely refers to an external keyboard command. |

For a player-facing cue, fill this in mentally or in an existing design record if the feature is complex.

| Who and why | Real source | Appears / changes / clears | Interference and fallback | Evidence |
|---|---|---|---|---|
| Gardener deciding when to stop holding a watering action | Active bed and its confirmed watering progress | Start on valid input, track the selected bed, clear on release, completion, leaving range or changing target | Keep the spout and soil visible. Provide a completion cue with a non-audio option and accommodate hold alternatives. | Try two beds, cancel midway, re-enter and finish. The next bed starts from its own value. |
| Rally driver judging entry speed | Vehicle speed in project units, converted once to the selected display unit | During driving, update readably and respect pause, reverse, resets and unit changes | Keep the bend visible. A legible number can accompany engine audio. | Compare the same run in both units. Check stationary, braking and restart. |
| Birdwatcher studying an outline | No continuous measurement required | Quiet by default. Field guide or assistance opens on request, then returns to observation. | Never strip captions, assistance or a way back. | Identify the bird in still play, reopen help and dismiss it without losing position. |

Do not add a watering meter merely because the example has one. If a tap completes watering immediately, a visible change to soil and a clear completion cue may be enough.

## Websites, apps, shops and dashboards

| Repeated pattern | Replace the assumption with a concrete decision | Test it |
|---|---|---|
| Centered superlative, two vague buttons and three equal feature cards on every home page | Use the user's actual question, useful evidence and the next step. A local trade may need service area and examples. A technical product may need a working example or compatibility table. | Hide the logo. Can someone say what is offered, who it serves and how to proceed? |
| Stacked glass cards, gradients, sparkle icons, tiny uppercase tags or a new editorial serif applied everywhere | Derive hierarchy from content and the project's type, material and brand. Try rows, a continuous canvas, a genuine cover, a map or a single focused task. Keep intentional flourishes. | Inspect at phone size and in grayscale. Can a reader distinguish action, status and decoration? |
| A fake browser frame or a generic render stands in for the product | Show the actual product, licensed project imagery, a clearly labeled concept or useful diagram. Preserve defining geometry, branding and materials. | Check crop, perspective, light, handles, labels, scale and continuity across views. |
| A wall of metric tiles, invented trends and no way to act | Start from the decision. Show comparable values, units, dates, source, denominator and uncertainty. Put actionable exceptions first. | Change the source data. Confirm sorting, filters, totals, zero vs missing, stale state and recovery. |
| Fake awards, ratings, countdowns, scarcity, live status or client logos | Remove unsupported claims. Use verifiable evidence or label fictional fixtures in a preview. Show real price, availability, obligations and exits. | Check provenance, expired offers, sold-out states and total cost. No invented social proof in production. |
| A beautiful form fails after submission | Use persistent labels, correct input types and useful examples. Keep valid values. Explain field errors, pending state, retry and what a receipt means. | Submit empty, invalid, valid and twice. Check keyboard, focus, back navigation and a slow connection. |
| Every block has filters, chevrons, toggles, action menus or “Learn more” | Use a real action verb with an object. Implement the whole action or leave out false affordances. Use ordinary platform patterns when they help recognition. | Follow every primary control and keyboard path. Ensure the result persists or explicitly explains why it cannot. |
| The product has been redesigned to resemble its own sales page | Put the work surface first. Keep current context, selection, useful density, shortcuts and undo. | A returning user can finish the frequent task without wading through introductory copy. |
| “Interactive” translates into scroll hijacking, hovering text and elaborate reveals | Choose interaction that clarifies cause and effect. Preserve reading order, touch, keyboard and reduced motion. | Skip the animation, use a small screen and navigate without a pointer. No content should be stranded. |

## Other outputs

| Work | Generic failure | Better response and check |
|---|---|---|
| Writing, email and support | Ceremonial opening, inflated promise, repeated three-part slogans, abstract reassurance | Lead with what happened and what the reader can do. Match the approved voice. Check dates, names, evidence, uncertainty and next contact. Preserve dialect and requested formality. |
| Research and recommendations | Many citations repeat one source or support a neighboring claim | Connect each material claim to a relevant passage. Separate primary evidence, expert advice, opinion and unresolved uncertainty. Say what would change the recommendation. |
| Teaching | Vocabulary dump, instant full solution, decorative quiz | Model one step in familiar language, show a common error and give a transfer question if wanted. Respect the learner's requested help level. |
| Data, charts and slides | Decorative curves, unsupported precision, tiny legends, every slide a card grid | Write the decision first. Select a chart suited to comparison, distribution or change. Label units and relevant uncertainty, offer the underlying table and check one value back to source. |
| Video, sound and illustration | Unrelated stock cutaways, inconsistent physical details, dramatic music that hides speech | Use shots that explain the actual moment. Verify time, identity, light, contact, sound balance, captions and the finished export. Make stylistic distortion deliberate. |
| Software and tools | New abstraction, dependency, settings panel or AI helper for one straightforward task | Follow the established project pattern. Check the normal invocation, real input, bad input, output, failure and retry. Preserve compatibility. |
| Physical projects | Beautiful render with no size, fit, clearance or usable sequence | Ground the result in supplied measurements and materials. Show a dimensioned view and reversible fit check. Flag limits of untested claims. |

## Finish with evidence

Report the improvement in ordinary language, such as “The order screen now puts overdue jobs first. Missing dates stay marked as unknown. I tested a delayed order and a retry.” Use only checks actually performed. A useful review names the obstacle, its consequence and a repair. Avoid describing someone's work as AI-generated.

The [evidence library](evidence-library.md) distinguishes findings about generated websites, observed game design problems, practitioner impressions and original examples. No cited evidence establishes an unnecessary speedometer as a reliable AI signal.
