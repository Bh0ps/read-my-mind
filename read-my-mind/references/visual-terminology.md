# Illustrated technical vocabulary

Explore **185 illustrated concepts**, organised by domain. Every indexed concept has an original diagram or visual comparison, a plain-English meaning and a practical application. These simplified illustrations explain concepts and do not represent actual measured data or screenshots of a project. Search the [interactive visual terminology atlas](../assets/visual-terminology-atlas.html) or open the individual pictures below. For game UI terminology see the dedicated [HUD atlas](game-huds.md); for visual styles use [game art](art-styles.md) and [UI styles](ui-styles.md).

Use the actual project and source documentation to choose a technique. For unfamiliar terms outside this index, identify the concept and provide an accurate visual example if it materially helps the user.

## Workflow

| Technical concept | Plain English | Practical use | Picture |
|---|---|---|---|
| GitHub task list | A Markdown checklist tracks concrete work and evidence. Checked means verified. | Use for multi-step work the user wants to follow. | [View diagram](../assets/technical-terms/github-task-list.png) |
| Plan mode | Planning settles uncertain architecture or creative direction before implementation. | Suggest /plan in Codex for open-ended builds; discover host support elsewhere. | [View diagram](../assets/technical-terms/plan-mode.png) |
| Goal mode | A durable objective gives the agent a measurable stopping condition and evidence loop. | Suggest /goal in Codex for scoped, long-running work with concrete completion. | [View diagram](../assets/technical-terms/goal-mode.png) |
| Acceptance criteria | Observable conditions showing whether the result meets the request. | Agree on these for a game slice, web flow, or feature. | [View diagram](../assets/technical-terms/acceptance-criteria.png) |
| Vertical slice | A small representative playable portion demonstrating the actual experience and pipeline. | Build early before producing a whole world. | [View diagram](../assets/technical-terms/vertical-slice.png) |
| Prototype | A quick experiment to learn whether an idea works before full production. | Use greybox art, placeholder assets and real mechanic behavior. | [View diagram](../assets/technical-terms/prototype.png) |
| Regression test | A check ensuring existing behavior remains supported after a change. | Retest representative entry points and edge cases. | [View diagram](../assets/technical-terms/regression-test.png) |
| Visual QA | Checking real renders against the brief, constraints, and meaningful states. | Use screenshots and actual interaction; compare matched views. | [View diagram](../assets/technical-terms/visual-qa.png) |

## Game design

| Technical concept | Plain English | Practical use | Picture |
|---|---|---|---|
| Player fantasy | The identity or experience the player wants to inhabit, expressed through actual actions. | Turn 'be a scavenger' into explore, salvage, upgrade and risk. | [View diagram](../assets/technical-terms/player-fantasy.png) |
| Core loop | The central repeatable sequence of decisions, actions and outcomes. | Prototype one complete loop before adding lots of content. | [View diagram](../assets/technical-terms/core-loop.png) |
| Metagame | The longer-term systems surrounding individual sessions or matches. | Design meaningful changes between sessions. | [View diagram](../assets/technical-terms/metagame.png) |
| MDA framework | Rules create player-system behaviors that lead to intended experiences. | Work backward from desired experience to testable rules. | [View diagram](../assets/technical-terms/mda-framework.png) |
| Agency | Players' decisions produce meaningful and understandable differences. | Give choices with tradeoffs and visible outcomes. | [View diagram](../assets/technical-terms/agency.png) |
| Competence | Feeling capable as skill improves and challenges become manageable. | Show useful feedback and opportunities to practice. | [View diagram](../assets/technical-terms/competence.png) |
| Autonomy | The player influences how they pursue goals. | Support more than one viable play style where appropriate. | [View diagram](../assets/technical-terms/autonomy.png) |
| Relatedness | The sense of connection with characters, players or a community. | Use cooperative goals, belonging and meaningful relationships. | [View diagram](../assets/technical-terms/relatedness.png) |
| Flow channel | Challenge and perceived skill should be suitably matched; flow is an experience hypothesis. | Tune with playtests, not a universal formula. | [View diagram](../assets/technical-terms/flow-channel.png) |
| Difficulty curve | Challenge evolves as players learn; spikes should be purposeful and readable. | Introduce a mechanic safely before asking for mastery. | [View diagram](../assets/technical-terms/difficulty-curve.png) |
| Game feel | Tactile impression arising from controllability, responsiveness and feedback. | Playtest controls, anticipation, animation timing, camera and sound together. | [View diagram](../assets/technical-terms/game-feel.png) |
| Game juice | Expressive sensory feedback responding to an action, such as particles, shake and sound. | Use selectively to emphasize meaningful actions and preserve accessibility. | [View diagram](../assets/technical-terms/game-juice.png) |
| Feedback loop | The player uses consequences to improve their next decision. | Make success, failure and next possible action understandable. | [View diagram](../assets/technical-terms/feedback-loop.png) |
| Affordance | A perceptible cue suggesting an object can be acted upon. | Use consistent highlights, shapes and prompt conventions. | [View diagram](../assets/technical-terms/affordance.png) |
| Signposting | Visual, spatial or audio clues explaining direction and intent. | Guide navigation organically, including accessible alternatives. | [View diagram](../assets/technical-terms/signposting.png) |
| Telegraph | Advance information allowing players to anticipate and respond to threats. | Enemy animation and audio should give an appropriate reaction window. | [View diagram](../assets/technical-terms/telegraph.png) |
| Hitstop | A deliberately brief freeze at impact to communicate weight. | Use measured timing, avoid input loss and reduce effects if needed. | [View diagram](../assets/technical-terms/hitstop.png) |
| Input buffering | Remembering a relevant recent input until the action can start. | Useful in action combat, platforming and animation transitions. | [View diagram](../assets/technical-terms/input-buffering.png) |
| Coyote time | A short permitted jump window just after stepping off a platform. | Makes jumping forgiving while keeping behavior consistent. | [View diagram](../assets/technical-terms/coyote-time.png) |
| Onboarding and FTUE | A first-time user experience that teaches the game through relevant actions. | Test with newcomers; avoid lengthy instruction before play. | [View diagram](../assets/technical-terms/onboarding-and-ftue.png) |
| Encounter pacing | The pattern of tension, variety and recovery through encounters. | Tune intensity and downtime for the intended genre. | [View diagram](../assets/technical-terms/encounter-pacing.png) |
| Skill ceiling | The depth of mastery a mechanic allows beyond basic competency. | Offer advanced techniques without blocking beginners. | [View diagram](../assets/technical-terms/skill-ceiling.png) |
| Emergent gameplay | Unscripted strategies arising from interacting rules and systems. | Test interesting combinations and preserve fair constraints. | [View diagram](../assets/technical-terms/emergent-gameplay.png) |
| Replayability | Reasons to return based on worthwhile variation, mastery, cooperation or exploration. | Evaluate whether replay is enjoyable without forced repetition. | [View diagram](../assets/technical-terms/replayability.png) |
| Horizontal progression | Unlocking different play styles without necessarily increasing power. | Avoid a single mandatory loadout and test viable alternatives. | [View diagram](../assets/technical-terms/horizontal-progression.png) |
| Vertical progression | A persistent increase in capability, level, damage, or other power metrics. | Balance pacing and keep earlier content meaningful where appropriate. | [View diagram](../assets/technical-terms/vertical-progression.png) |
| Reward schedule | When and how players receive meaningful outcomes. | Tie rewards to enjoyable behavior; avoid coercive schedules. | [View diagram](../assets/technical-terms/reward-schedule.png) |
| Fail-forward | A failure can provide useful information or a new direction. | Use recoverable mistakes and fair consequences. | [View diagram](../assets/technical-terms/fail-forward.png) |

## Game economy

| Technical concept | Plain English | Practical use | Picture |
|---|---|---|---|
| Economy source | A rule creating currency or items in the economy. | Track the amount and frequency each source produces. | [View diagram](../assets/technical-terms/economy-source.png) |
| Economy sink | A rule removing currency or items from circulation. | Use understandable meaningful sinks; measure actual affordability. | [View diagram](../assets/technical-terms/economy-sink.png) |
| Economy balance | The relationship between sources, sinks, prices and progression time. | Model several player journeys and check observed values. | [View diagram](../assets/technical-terms/economy-balance.png) |
| Currency inflation | Rising currency supply or prices can weaken savings and progression. | Measure supply, spending and purchasing power by cohort. | [View diagram](../assets/technical-terms/currency-inflation.png) |
| Drop rate | Probability of an eligible random reward. These rates are illustrative. | Define denominator, actual probabilities and applicable policy. | [View diagram](../assets/technical-terms/drop-rate.png) |
| Pity system | A documented mechanism bounding repeated unsuccessful random reward attempts. | If random rewards are appropriate, communicate rules and avoid misleading incentives. | [View diagram](../assets/technical-terms/pity-system.png) |
| Price elasticity | Sensitivity of demand to price change; actual relationship varies. | Consider fairness and measure data rather than guessing willingness to pay. | [View diagram](../assets/technical-terms/price-elasticity.png) |
| Premium purchase | A one-time purchase for game access, often with optional additional content. | Fit a complete product with transparent pricing. | [View diagram](../assets/technical-terms/premium-purchase.png) |
| DLC | Downloadable content sold or provided separately from the base game. | Make added value clear and manage compatibility and entitlements. | [View diagram](../assets/technical-terms/dlc.png) |
| Cosmetics | Optional visual changes without changing competitive power. | Use previewable original items and honest descriptions. | [View diagram](../assets/technical-terms/cosmetics.png) |
| Battle pass | A progression track offering rewards, sometimes with a paid tier. | Make duration, requirements and benefits explicit; avoid coercive pressure. | [View diagram](../assets/technical-terms/battle-pass.png) |
| Subscription | A recurring charge for ongoing access or benefits. | Communicate cadence, benefits, cancellation and ownership clearly. | [View diagram](../assets/technical-terms/subscription.png) |
| Rewarded ad | An optional ad exchange for a disclosed benefit. | Provide a genuine skip route; follow platform and age restrictions. | [View diagram](../assets/technical-terms/rewarded-ad.png) |
| Pay-to-win | Paid mechanical advantage can undermine fairness or integrity. | Avoid adding unfair advantages, especially in competitive gameplay. | [View diagram](../assets/technical-terms/pay-to-win.png) |
| Entitlement | An authoritative record of what an account is allowed to use. | Handle retry, duplicate receipt, restore, revoke, and offline behavior as appropriate. | [View diagram](../assets/technical-terms/entitlement.png) |
| Receipt validation | Checking a platform transaction before granting paid content or currency. | Follow current platform APIs and test duplicate deliveries without real charges. | [View diagram](../assets/technical-terms/receipt-validation.png) |
| Conversion rate | Share of a defined population who performs a desired action. | Specify cohort, period and denominator; example numbers are fictional. | [View diagram](../assets/technical-terms/conversion-rate.png) |
| Retention | Share of a cohort that returns in defined periods after joining. | Compare like cohorts; correlate with player experience and context. | [View diagram](../assets/technical-terms/retention.png) |
| ARPDAU | Average revenue per daily active user for a defined day. | Illustrative math only; never sacrifice fun or fair player treatment to maximize it. | [View diagram](../assets/technical-terms/arpdau.png) |
| ARPPU | Average revenue per paying user over a defined period. | Separate from revenue per active user and define timeframe. | [View diagram](../assets/technical-terms/arppu.png) |
| LTV and CAC | Compare estimated user lifetime contribution with acquisition cost. | Use consistent scope and validate assumptions; no universal target. | [View diagram](../assets/technical-terms/ltv-and-cac.png) |
| Analytics funnel | A sequence of user events showing where journeys are interrupted. | Use privacy-aware events and investigate experience, not just percentages. | [View diagram](../assets/technical-terms/analytics-funnel.png) |

## Gameplay systems

| Technical concept | Plain English | Practical use | Picture |
|---|---|---|---|
| State machine | A model of mutually exclusive states with explicit allowed transitions. | Use for locomotion, menu, AI or game state. | [View diagram](../assets/technical-terms/state-machine.png) |
| Behavior tree | Hierarchy of decisions and actions controlling agent behavior. | Inspect conditions, failures and recovery in actual play. | [View diagram](../assets/technical-terms/behavior-tree.png) |
| Navigation mesh | Representation of traversable surfaces used for agent navigation. | Inspect blocked areas, slopes, links and runtime changes. | [View diagram](../assets/technical-terms/navigation-mesh.png) |
| Pathfinding | Searching a navigation representation for a viable route to a goal. | Verify varied routes, dynamic obstacles and unreachable destinations. | [View diagram](../assets/technical-terms/pathfinding.png) |
| Raycast | Query for relevant intersections along a line. | Use for interaction, ground checks or line-of-sight; choose filters. | [View diagram](../assets/technical-terms/raycast.png) |
| Rigid body | A simulated object having mass and possibly rotational motion. | Tune against actual contact and supported timestep. | [View diagram](../assets/technical-terms/rigid-body.png) |
| Collision shape | Geometry representing where physical or query interactions occur. | Use appropriate simplified shapes, match player expectations. | [View diagram](../assets/technical-terms/collision-shape.png) |
| Hitbox and hurtbox | Volumes that represent attack reach and vulnerable targets. | Make signals readable and test hit timing, authority and collision filters. | [View diagram](../assets/technical-terms/hitbox-and-hurtbox.png) |
| Center of mass | Effective balance point of a body under gravity and forces. | Adjust vehicle stability in measured tests, not by arbitrary offsets. | [View diagram](../assets/technical-terms/center-of-mass.png) |
| Traction | Tire/surface grip transferring force for acceleration, braking and steering. | Measure slip and handling on representative surfaces. | [View diagram](../assets/technical-terms/traction.png) |
| Suspension | Mechanism allowing wheel movement and managing ride response. | Tune travel, stiffness and damping together using driving tests. | [View diagram](../assets/technical-terms/suspension.png) |
| Inertia and damping | Inertia resists changes of motion; damping dissipates movement over time. | Use separate control and physics parameters to achieve desired feel. | [View diagram](../assets/technical-terms/inertia-and-damping.png) |
| Steering curve | A mapping from speed or input to steering response. | Avoid abrupt instability; test acceleration, turn radius and recovery. | [View diagram](../assets/technical-terms/steering-curve.png) |
| Fixed timestep | Regular simulation steps independent of render intervals. | Use engine timing conventions to maintain predictable motion. | [View diagram](../assets/technical-terms/fixed-timestep.png) |
| Delta time | Elapsed time between updates, often used for frame-rate-independent motion. | Use the right clock and fixed physics step for the operation. | [View diagram](../assets/technical-terms/delta-time.png) |
| Interpolation | Estimating intermediate values between observed states. | Use for visual smoothing without misrepresenting simulation authority. | [View diagram](../assets/technical-terms/interpolation.png) |
| Inverse kinematics (IK) | Solving joint poses to reach a target such as foot placement. | Check contact, constraints and blend transitions in-engine. | [View diagram](../assets/technical-terms/inverse-kinematics-ik.png) |
| Root motion | Character animation provides movement of the root transform. | Choose ownership based on gameplay, prediction and animation constraints. | [View diagram](../assets/technical-terms/root-motion.png) |
| Animation blending | Mixing animated poses or clips to produce coherent transitions. | Check directional changes, sync and foot sliding. | [View diagram](../assets/technical-terms/animation-blending.png) |
| Procedural generation | Creating content through algorithms and constraints, often reproducibly seeded. | Use meaningful variation and solvability and placement checks. | [View diagram](../assets/technical-terms/procedural-generation.png) |
| World streaming | Loading world regions and assets around the player's needs. | Test traversal, memory and visible transitions. | [View diagram](../assets/technical-terms/world-streaming.png) |
| Level of detail (LOD) | Changing asset complexity with distance or projected screen size. | Check popping, silhouette and measured performance. | [View diagram](../assets/technical-terms/level-of-detail-lod.png) |
| Object pooling | Reusing objects rather than repeatedly allocating and destroying them. | Use when profiling identifies costly allocation/churn; reset state fully. | [View diagram](../assets/technical-terms/object-pooling.png) |
| Server authority | A trusted simulation decides important shared game outcomes. | Validate requests and test legitimate concurrent player actions. | [View diagram](../assets/technical-terms/server-authority.png) |
| Replication | Transmitting selected state to remote clients over a network. | Choose authority, relevancy, update frequency and supported engine mechanisms. | [View diagram](../assets/technical-terms/replication.png) |
| Client prediction | Displaying a likely result immediately while waiting for authoritative state. | Test latency and corrections without trusting clients with important outcomes. | [View diagram](../assets/technical-terms/client-prediction.png) |
| Reconciliation | Adjust predicted local state using authoritative updates. | Make corrections responsive and avoid visible snap when feasible. | [View diagram](../assets/technical-terms/reconciliation.png) |
| Frame pacing | Consistency of render frame durations; spikes can feel worse than the average FPS suggests. | Profile representative scenes on target hardware. | [View diagram](../assets/technical-terms/frame-pacing.png) |
| Profiling | Measuring where time, memory, or resources are spent. | Optimize identified constraints, not just speculative settings. | [View diagram](../assets/technical-terms/profiling.png) |

## Unreal Engine

| Technical concept | Plain English | Practical use | Picture |
|---|---|---|---|
| Unreal project | The engine project manifest, source assets and code define the game. | Identify exact version, repository conventions and existing build targets. | [View diagram](../assets/technical-terms/unreal-project.png) |
| Actor | A placeable or spawnable object in an Unreal world. | Use when an object needs identity, transform or gameplay lifetime. | [View diagram](../assets/technical-terms/actor.png) |
| Actor Component | Reusable behavior or data attached to an Actor. | Favor appropriate existing components and avoid unnecessary duplication. | [View diagram](../assets/technical-terms/actor-component.png) |
| Pawn and Character | A Pawn can be possessed; Character includes common humanoid movement support. | Choose based on input and movement requirements. | [View diagram](../assets/technical-terms/pawn-and-character.png) |
| Player Controller | Framework object managing player control of a pawn and input context. | Handle local/player-specific input and possession appropriately. | [View diagram](../assets/technical-terms/player-controller.png) |
| GameMode | Server-side Unreal gameplay rules for the current game/mode. | Use for authoritative rules, not client-displayed shared state. | [View diagram](../assets/technical-terms/gamemode.png) |
| GameState | Replicated match/world state visible to appropriate clients. | Keep authoritative updates and UI projection coherent. | [View diagram](../assets/technical-terms/gamestate.png) |
| PlayerState | Replicated data associated with a player independent of their current pawn. | Use for score/team and relevant shared player information. | [View diagram](../assets/technical-terms/playerstate.png) |
| GameInstance | Longer-lived object persisting across map transitions in a running instance. | Use for appropriate local session services; not a replicated authority store. | [View diagram](../assets/technical-terms/gameinstance.png) |
| Subsystem | An auto-instanced service with an engine-defined lifetime. | Choose scope based on ownership and lifetime. | [View diagram](../assets/technical-terms/subsystem.png) |
| Blueprint | Visual scripting for Unreal gameplay logic, assets and integration. | Use readable graphs, explicit dependencies and compile/test relevant assets. | [View diagram](../assets/technical-terms/blueprint.png) |
| Unreal C++ | Native code used for gameplay types, underlying systems and engine integration. | Follow project conventions, reflection macros and compatible build toolchain. | [View diagram](../assets/technical-terms/unreal-c.png) |
| Blueprint Interface | A shared callable contract across compatible Blueprint implementations. | Use when behavior varies by actor type and the caller need not know implementation. | [View diagram](../assets/technical-terms/blueprint-interface.png) |
| Event Dispatcher | A delegate-style event notifying bound listeners. | Bind/unbind consistently with lifetimes; avoid redundant polling. | [View diagram](../assets/technical-terms/event-dispatcher.png) |
| Enhanced Input | Input mapping framework supporting actions, contexts, modifiers and triggers. | Use project-specific mapping, rebinding and input-device behaviors. | [View diagram](../assets/technical-terms/enhanced-input.png) |
| Gameplay Ability System (GAS) | Framework for gameplay abilities, attributes and effects with networking support. | Use when complexity justifies it; avoid adopting it for a trivial action. | [View diagram](../assets/technical-terms/gameplay-ability-system-gas.png) |
| Gameplay tags | Hierarchical names for gameplay classification and matching. | Use a controlled taxonomy and actual tags registered in the project. | [View diagram](../assets/technical-terms/gameplay-tags.png) |
| UMG | Unreal Motion Graphics is Unreal's UI authoring system. | Create responsive widgets and verify focus, controller and data binding. | [View diagram](../assets/technical-terms/umg.png) |
| Slate | Unreal's lower-level C++ declarative UI framework. | Use when extending editor or custom native UI as justified. | [View diagram](../assets/technical-terms/slate.png) |
| CommonUI | Unreal plugin for cross-platform UI input, navigation and activatable widgets. | Use when available and appropriate for menus and controller support. | [View diagram](../assets/technical-terms/commonui.png) |
| Lumen | Unreal dynamic global illumination and reflections on supported paths/platforms. | Verify feature support, quality settings and GPU budget. | [View diagram](../assets/technical-terms/lumen.png) |
| Nanite | Virtualized geometry technology for supported mesh/material/platform cases. | Profile actual scenes; check limitations of target rendering path. | [View diagram](../assets/technical-terms/nanite.png) |
| Virtual Shadow Maps | Unreal shadow-mapping technology with virtualized high-resolution pages. | Choose compatible shadow/rendering settings and measure cost. | [View diagram](../assets/technical-terms/virtual-shadow-maps.png) |
| Material graph | Node graph calculating surface render properties. | Use appropriate material domain, instances and texture settings. | [View diagram](../assets/technical-terms/material-graph.png) |
| Material instance | Derived material changing exposed parameters without recreating underlying graph. | Reuse shader behavior and vary parameters intentionally. | [View diagram](../assets/technical-terms/material-instance.png) |
| World Partition | Unreal world subdivision and streaming system for large levels. | Respect data layers and existing world setup, test traversals and builds. | [View diagram](../assets/technical-terms/world-partition.png) |
| Data Layers | World/content organization and activation via data layers where supported. | Use layer scheme and verify runtime behavior. | [View diagram](../assets/technical-terms/data-layers.png) |
| Niagara | Visual effects system for particles and reactive effects. | Use CPU or GPU simulation appropriate to visibility, platform and cost. | [View diagram](../assets/technical-terms/niagara.png) |
| Animation Blueprint | An animation graph with logic to calculate skeletal motion. | Check transitions, asset retargeting and runtime performance. | [View diagram](../assets/technical-terms/animation-blueprint.png) |
| Control Rig | Unreal procedural/artist-driven rigging and animation tools. | Choose rig/animation workflow based on existing assets and requirements. | [View diagram](../assets/technical-terms/control-rig.png) |
| MetaSounds | Sound synthesis and procedural audio graph system. | Tie sound variations to meaningful gameplay data and budget. | [View diagram](../assets/technical-terms/metasounds.png) |
| Chaos Physics | Unreal physics engine for supported body, vehicle, cloth or other simulation features. | Use native physics features and test real behavior. | [View diagram](../assets/technical-terms/chaos-physics.png) |
| Play In Editor (PIE) | Run a level inside the Unreal editor for rapid development tests. | Also test standalone/packaged and multiplayer when target requires it. | [View diagram](../assets/technical-terms/play-in-editor-pie.png) |
| Unreal Insights | Tracing/profiling tools for diagnosing time and system behavior. | Capture a reproducible scenario; compare traces for same workload. | [View diagram](../assets/technical-terms/unreal-insights.png) |
| Cooking and packaging | Preparing assets and bundling a game for the chosen runtime target. | Use compatible build settings and validate the actual package. | [View diagram](../assets/technical-terms/cooking-and-packaging.png) |

## Rendering and art

| Technical concept | Plain English | Practical use | Picture |
|---|---|---|---|
| PBR | Physically based rendering models material response to light using supported properties. | Choose appropriate material maps and test lighting conditions. | [View diagram](../assets/technical-terms/pbr.png) |
| Albedo / base color | A material's underlying color property before lighting contributions. | Avoid baking unintended lighting into base color in a PBR pipeline. | [View diagram](../assets/technical-terms/albedo-base-color.png) |
| Metallic | A parameter controlling how a material's light response behaves as metal or dielectric. | Use sensible values and inspect under representative lighting. | [View diagram](../assets/technical-terms/metallic.png) |
| Roughness | Microstructure changes reflection sharpness and highlight breadth. | Match material reference and avoid treating all assets as shiny. | [View diagram](../assets/technical-terms/roughness.png) |
| Normal map | A texture encodes perturbed surface normals for detailed lighting without extra geometry. | Use appropriate color settings, tangent conventions and texture maps. | [View diagram](../assets/technical-terms/normal-map.png) |
| UV mapping | Coordinates relating a mesh surface to a texture image. | Check seams, texel density, stretching and lightmap requirements. | [View diagram](../assets/technical-terms/uv-mapping.png) |
| Texture atlas | Multiple texture regions packed into one image. | Useful for sprites/material grouping; check padding, filtering and batching. | [View diagram](../assets/technical-terms/texture-atlas.png) |
| Shader | A GPU program or engine material expression affecting rendering. | Use engine-supported shader systems and profile representative output. | [View diagram](../assets/technical-terms/shader.png) |
| Global illumination | Light transported indirectly between surfaces as well as directly from sources. | Select supported GI technology and verify bounced illumination. | [View diagram](../assets/technical-terms/global-illumination.png) |
| Color bleed | Indirect light picks up surface color and affects nearby objects. | Check subtle lighting cue under consistent exposure. | [View diagram](../assets/technical-terms/color-bleed.png) |
| Ambient occlusion | Approximates reduced ambient visibility near contacting/adjacent surfaces. | Use restrained values and avoid unnaturally dirty creases. | [View diagram](../assets/technical-terms/ambient-occlusion.png) |
| Soft shadows | Shadow edges soften based on light source size and geometry or approximation. | Match lighting direction, softness, scale and device budget. | [View diagram](../assets/technical-terms/soft-shadows.png) |
| Reflection probe | Captures or approximates surrounding radiance for reflective materials. | Use supported reflection method and correct probe placement. | [View diagram](../assets/technical-terms/reflection-probe.png) |
| Volumetric fog | Light scattering through a volume produces visible shafts and depth cues. | Balance atmosphere against visibility, performance and accessibility. | [View diagram](../assets/technical-terms/volumetric-fog.png) |
| Tone mapping | Converts scene intensity to displayable brightness while shaping contrast. | Tune with exposure, color grading and representative scenes. | [View diagram](../assets/technical-terms/tone-mapping.png) |
| Exposure | Controls mapping of scene brightness into the rendered image. | Inspect bright/dark transitions and intended camera behavior. | [View diagram](../assets/technical-terms/exposure.png) |
| Anti-aliasing | Reduces sampling artifacts such as jagged edges or temporal shimmer. | Choose supported method, check motion, sharpness and performance. | [View diagram](../assets/technical-terms/anti-aliasing.png) |
| Render scale | Renders at an internal resolution that may differ from the final display. | Profile quality and cost; avoid promising native resolution without measurement. | [View diagram](../assets/technical-terms/render-scale.png) |
| Post-processing | Image effects applied to rendered scene data in a pipeline. | Use restrained settings and provide accessibility options. | [View diagram](../assets/technical-terms/post-processing.png) |
| Bloom | Light-spread effect around bright regions. | Avoid obscuring text or gameplay-critical contrast. | [View diagram](../assets/technical-terms/bloom.png) |
| Depth of field | Lens-like focus that blurs out-of-focus distances. | Use for cinematic framing and avoid impairing active gameplay. | [View diagram](../assets/technical-terms/depth-of-field.png) |
| Particles and VFX | Simulated or authored visual effects supporting action, environment and feedback. | Profile dense scenes and maintain legibility/reduced-effects options. | [View diagram](../assets/technical-terms/particles-and-vfx.png) |
| Draw call | Command to draw primitives, often impacted by batching and renderer architecture. | Profile calls and bottlenecks before optimization. | [View diagram](../assets/technical-terms/draw-call.png) |
| Overdraw | Shading the same pixels multiple times can cost rendering time. | Profile overlapping transparent UI, particles and geometry. | [View diagram](../assets/technical-terms/overdraw.png) |
| Pixel art | Artwork constructed on a deliberate pixel grid with intentional clusters and edges. | Preserve pixel scale and avoid accidental blur where appropriate. | [View diagram](../assets/technical-terms/pixel-art.png) |
| Cel shading | A stylized shading approach with distinct tonal bands. | Pair with coherent shape language, art direction and lighting. | [View diagram](../assets/technical-terms/cel-shading.png) |
| Low-poly | A style/modeling choice using relatively few polygons or visible simplified forms. | Preserve silhouette and avoid assuming polygon count alone controls performance. | [View diagram](../assets/technical-terms/low-poly.png) |

## Web and product

| Technical concept | Plain English | Practical use | Picture |
|---|---|---|---|
| Visual hierarchy | Relative prominence guiding attention. | Inspect the actual layout and focus the user's next action. | [View diagram](../assets/technical-terms/visual-hierarchy.png) |
| Typography scale | A systematic set of type sizes supporting distinct roles. Values shown are examples. | Use the project's font and readable sizes rather than fixed universal values. | [View diagram](../assets/technical-terms/typography-scale.png) |
| Grid and alignment | A layout structure positioning related elements coherently. | Check desktop and mobile layouts against actual content. | [View diagram](../assets/technical-terms/grid-and-alignment.png) |
| Whitespace | Intentional empty space that clarifies grouping and priority. | Improve density without making meaningful content hard to reach. | [View diagram](../assets/technical-terms/whitespace.png) |
| Design tokens | Named reusable design values such as color, spacing and typography. | Prefer semantic roles and consistent responsive variants. | [View diagram](../assets/technical-terms/design-tokens.png) |
| Responsive layout | Adapting content and controls to available space and input mode. | Test actual widths, zoom, keyboard/touch and content lengths. | [View diagram](../assets/technical-terms/responsive-layout.png) |
| Breakpoint | A condition where layout rules change based on available space or context. | Use content-driven thresholds and real size tests. | [View diagram](../assets/technical-terms/breakpoint.png) |
| Microinteraction | A small interaction supplying feedback or making state clear. | Keep motion purposeful and support keyboard/reduced motion. | [View diagram](../assets/technical-terms/microinteraction.png) |
| Parallax | Apparent depth from layers moving at different rates. | Use sparingly, verify mobile performance and reduce motion on preference. | [View diagram](../assets/technical-terms/parallax.png) |
| Glassmorphism | Layered visual style using translucency, blur and edge treatment. | Maintain contrast on changing content and a fallback. | [View diagram](../assets/technical-terms/glassmorphism.png) |
| Affordance and focus | Visual and semantic clues help users discover actions and focus. | Test keyboard navigation and meaningful control behavior. | [View diagram](../assets/technical-terms/affordance-and-focus.png) |
| Information architecture | Organizing content and navigation around user goals. | Test whether real visitors can find the intended information. | [View diagram](../assets/technical-terms/information-architecture.png) |
| Call to action | An action label and presentation guiding a desired next step. | Make the promise and destination truthful and consistent. | [View diagram](../assets/technical-terms/call-to-action.png) |
| Loading and skeleton state | Temporary state showing that content is being retrieved or prepared. | Avoid fake progress and handle errors and empty states. | [View diagram](../assets/technical-terms/loading-and-skeleton-state.png) |
| Core Web Vitals | User-centered web loading, interaction responsiveness and layout stability metrics. | Use representative measurements and current web.dev thresholds. | [View diagram](../assets/technical-terms/core-web-vitals.png) |
| WCAG contrast | Relative contrast and other accessibility criteria support readable content. | Check applicable WCAG criteria and context; color alone is insufficient. | [View diagram](../assets/technical-terms/wcag-contrast.png) |

## Software and data

| Technical concept | Plain English | Practical use | Picture |
|---|---|---|---|
| API contract | A documented interface specifying how components exchange data. | Verify actual inputs, outputs, errors and version compatibility. | [View diagram](../assets/technical-terms/api-contract.png) |
| Webhooks | An event-triggered request delivered by a service to a configured receiver. | Verify ownership, delivery, retries and idempotent handlers. | [View diagram](../assets/technical-terms/webhooks.png) |
| Persistence | Retaining state across runtime or session boundaries. | Verify the real save/load path and user ownership. | [View diagram](../assets/technical-terms/persistence.png) |
| Authentication and authorization | Authentication establishes identity; authorization decides permitted actions. | Test legitimate access and isolation across intended roles. | [View diagram](../assets/technical-terms/authentication-and-authorization.png) |
| Idempotency | Repeating an operation safely yields the same intended effect. | Use for retries, purchases and event handling where relevant. | [View diagram](../assets/technical-terms/idempotency.png) |
| Caching | Keeping reusable data close to reduce repeated work or latency. | Handle staleness/cache invalidation and measure benefit. | [View diagram](../assets/technical-terms/caching.png) |
| Pagination | Retrieving result chunks rather than loading an entire collection. | Preserve stable sort, filtering and edge cases. | [View diagram](../assets/technical-terms/pagination.png) |
| Transaction | Grouping operations into a consistent whole according to data-store semantics. | Test partial failures and concurrent attempts. | [View diagram](../assets/technical-terms/transaction.png) |
| Pivot table | Summarizes tabular data by selected grouping and calculations. | Reconcile totals to source and test filter changes. | [View diagram](../assets/technical-terms/pivot-table.png) |
| Data reconciliation | Checking that separate data records or calculations agree where expected. | Investigate mismatches and preserve original data meaning. | [View diagram](../assets/technical-terms/data-reconciliation.png) |
| Correlation | A statistical association does not establish a causal mechanism. | Use suitable methods and report uncertainty. | [View diagram](../assets/technical-terms/correlation.png) |
| KPI | Measure tied to an explicit business or project objective. | Choose metrics supporting decisions and define denominator. | [View diagram](../assets/technical-terms/kpi.png) |

## Media and physical

| Technical concept | Plain English | Practical use | Picture |
|---|---|---|---|
| Match cut | A cut using corresponding visual, movement or thematic elements. | Watch at playback speed for intentional continuity. | [View diagram](../assets/technical-terms/match-cut.png) |
| J-cut and L-cut | Audio begins before or continues after the visual cut. | Use to guide attention, pacing, and avoid an audible seam. | [View diagram](../assets/technical-terms/j-cut-and-l-cut.png) |
| Audio ducking | Temporarily lower one audio source under another such as narration. | Preserve voice intelligibility and natural dynamics. | [View diagram](../assets/technical-terms/audio-ducking.png) |
| Prosody | Speech rhythm, stress, pitch and phrasing. | Listen in context and follow approved voice examples. | [View diagram](../assets/technical-terms/prosody.png) |
| Parametric CAD | A model built from editable dimensions and dependencies. | Change representative values and verify remaining geometry. | [View diagram](../assets/technical-terms/parametric-cad.png) |
| Clearance and tolerance | Clearance is space between parts; tolerance is allowed dimensional variation. | Design based on actual manufacturing process and measurements. | [View diagram](../assets/technical-terms/clearance-and-tolerance.png) |
| Snap fit | A retention feature that deforms to engage another feature. | Check material, load, access, tolerances, repeated use and physical testing. | [View diagram](../assets/technical-terms/snap-fit.png) |
| Overhang and bridge | Additive-manufacturing geometry extending away from or across support. | Check slicer settings, material and actual process limits. | [View diagram](../assets/technical-terms/overhang-and-bridge.png) |

## Further reading

- [Agent workflow and GitHub task lists](agent-workflow.md)
- [Game design and monetization](game-design-and-monetization.md)
- [Unreal Engine](unreal-engine.md)
- [Game development experts](experts/games.md)
- [HUD design](game-huds.md)
- [Plain-English domain language](domain-language.md)
- [Khronos glTF PBR material model](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html#materials)
- [Web Vitals](https://web.dev/articles/vitals)
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/)
- [GitHub task list syntax](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax#task-lists)
