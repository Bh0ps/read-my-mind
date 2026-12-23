# Plain-English to technical intent

See [vibe-coding vocabulary](vibe-coding.md) for “swarm” and spoken corrections. For “it lags”, [test the likely bottleneck](game-performance.md). For media terms consult [shot direction](ai-video.md) and [speech direction](ai-voice.md).

If “too AI”, “generic”, “too much on screen” or “missing something” is the symptom, inspect the task and state first with [the design review](design-review.md). Use [context and language](people-and-context.md) to adapt questions and checks across audiences. The same phrase can call for different changes.

This is a contextual vocabulary aid, not a feature checklist or a fixed dictionary. Locate the relevant section by domain or search for the user's phrase and its synonyms. Consider the current platform, files, audience, intended sensation or behavior, and feasible alternatives. Select the concept that explains the desired result. If the wording is new, use the same mapping from desired experience to candidate concept to observable outcome, with official domain documentation when technical meaning is uncertain.

For an unfamiliar technical term or visual brief, browse the [illustrated technical vocabulary](visual-terminology.md), [HUD atlas](game-huds.md), [game art](art-styles.md) and [UI style atlas](ui-styles.md). For a game concept or economic model, consult [game design and monetization](game-design-and-monetization.md). For an Unreal-specific term consult [Unreal Engine](unreal-engine.md).

Sections: [web/UI](#websites-and-application-interfaces) · [software](#software-and-backend-systems) · [games](#games-worlds-and-simulation) · [3D](#3d-art-cad-and-physical-builds) · [media](#video-audio-and-content) · [commerce](#stores-marketing-and-discovery) · [data](#data-spreadsheets-and-research) · [writing](#writing-documents-and-education) · [automation](#automation-release-and-operations) · [security](#security-privacy-and-reliability).

## Websites and application interfaces

Useful capabilities to discover: frontend design, design refinement, visual audit, accessibility, browser interaction, image generation, product design, website building.

| The user might say | Possible technical meaning | Observable outcome |
|---|---|---|
| Looks cheap, like a template, too much AI | Visual hierarchy, grid, typography scale, whitespace, art direction, component consistency, credible imagery, removal of generic filler | Compare rendered screens with the requested brand and approved examples; primary actions and content feel clear. |
| Make it clean, modern, premium, less busy | Information architecture, visual density, alignment, semantic color tokens, type pairing, restrained borders and decoration | Navigation is easy, content readable, and priority visible at the intended screen size. |
| It should flow naturally, no awkward jumps | Scroll transitions, layout stability, easing, microinteractions, focus management | Representative scroll and navigation paths feel coherent; no unwanted movement or lost focus. |
| Make the page cinematic, things should move as I scroll | Scroll-driven animation, parallax, sticky sections, reveal transitions, motion paths, video or image sequences | Check the actual scroll narrative on desktop and phone, including an appropriate reduced-motion experience. |
| Make it like glass, frosted or see-through | Translucency, backdrop blur, layered contrast, specular highlights, material treatment | Surfaces retain adequate legibility against variable content. |
| The phone version is messy or buttons too small | Responsive layout, breakpoints, container queries, touch targets, viewport, wrapping, safe areas | Main flows fit and work on realistic mobile widths. |
| It feels slow or blank for too long | Perceived performance, LCP, INP, CLS, lazy loading, asset optimization, skeleton/loading states | Measure loading and interaction on representative devices/network; verify meaningful state feedback. |
| I can't find where to click or get back | Navigation, affordances, calls to action, breadcrumbs, discoverability, error recovery | User can complete the target journey and return without guessing. |
| Make it accessible / easy for everyone | Semantic HTML, keyboard navigation, focus order, alternative text, contrast, screen-reader labels, reduced motion | Critical actions and content work with keyboard, zoom and relevant assistive technology. |
| It should feel like a real app | Persistent state, coherent navigation, functional forms, error/empty/loading states, state restoration | Complete real user workflows through the normal entry point; confirm state persists correctly. |
| Make the page easy for me to change later | CMS, reusable content modules, content schema, static-site generation, editable configuration | Edit and preview representative content through an appropriate normal workflow. |
| Make this particular part stand out | Contrast, hierarchy, focal point, type weight, composition, whitespace | The requested item gains emphasis while nearby content remains readable. |
| Fix the rough edges / make it consistent | Design system, shared components, design tokens, spacing, border radii, hover/focus states | Comparable components behave and look consistently without changing the intended hierarchy. |

## Software and backend systems

Useful capabilities to discover: repository-specific implementation, code review, debugging, database, API integration, testing, developer docs.

| The user might say | Possible technical meaning | Observable outcome |
|---|---|---|
| This part is slow / keeps hanging | Profiling, latency, request waterfalls, database queries, caching, batching, blocking I/O | Identify the bottleneck, compare measured performance, and test affected flows. |
| I want it to remember where I left off | Persistence, sessions, user preferences, local storage, server storage, resume state | Exit and return through normal entry points; correct state is restored with proper ownership. |
| The two sides should talk to each other | API contract, event-driven integration, data mapping, webhooks, synchronization | A real request or event arrives, is validated, and updates the intended state. |
| Make the same thing work for everyone | Authentication, authorization, roles, multi-user isolation, account-specific settings | Different authorized users see correct data and permissions. |
| It crashes / I lose work | Exception handling, transactionality, idempotency, retries, recovery, autosave | Reproduce the failure, fix its cause and exercise retry or recovery paths. |
| I don't want to keep changing the same thing | Shared configuration, reusable components, single source of truth, domain model, templates | Change one intended source and confirm the dependent outputs update correctly. |
| Make it easy to add more things later | Extensibility, separation of concerns, data model, stable interfaces, coherent module boundaries | Demonstrate the likely extension with a small, readable change; fit existing architecture. |
| Make it handle more people or bigger files | Scalability, throughput, concurrency, pagination, streaming, queues, resource bounds | Measure representative workload, failure behavior and operational capacity without guessing the bottleneck. |
| It works on your computer but not mine | Environment drift, dependencies, configuration, platform compatibility, reproducible build | Reproduce in the user's supported environment or document the specific unverified dependency. |
| Can we connect it to my account? | OAuth, identity provider, API credentials, scopes, account linking | Confirm supported authentication and appropriate permission for the operation. |
| Check that nothing else gets broken | Regression verification, integration tests, compatibility, migration checks | Exercise affected and representative existing flows using actual data shapes. |

## Games, worlds and simulation

Useful capabilities to discover: game visuals, engine-specific workflow, scene or terrain authoring, animation, interaction, balancing, game performance, playtesting.

| The user might say | Possible technical meaning | Observable outcome |
|---|---|---|
| World feels flat, empty, dead or repetitive | Environmental storytelling, points of interest, ambient motion and audio, NPC activity, encounter pacing, terrain variation | Explore from the player's perspective; check variation, readability and performance. |
| I want the creatures or people to feel intelligent | Agent behaviors, state machine, behavior trees, pathfinding, navigation, perception, simulation schedules | Observe varied interactions, obstacle handling, recovery and meaningful behavior from the player's view. |
| Make it feel heavy, grounded, floaty or snappy | Movement controller, acceleration/deceleration, gravity, friction, inertia, input buffering, camera response | Playtest desired feel across representative movement and interaction cases. |
| Car slides, bounces or won't turn properly | Suspension, traction, center of mass, steering curve, friction, collision geometry, physics constraints | Test steering, braking, turning radius, uneven terrain and recovery under supported conditions. |
| Make it look like real light or "global elimination" | Global illumination, indirect light, ambient occlusion, color bounce, shadows, tone mapping, exposure | Verify the actual lighting cue the user wants in the target engine and device. |
| I want a ray-traced, crisp, 4K sort of look | Reflections, physically based materials, anti-aliasing, render scale, high-quality textures, shadow filtering | Compare representative rendered frames and frame times; use engine-supported effects. |
| It should look foggy, rainy, cinematic, atmospheric | Volumetrics, weather, particles, depth cues, color grading, lighting, soundscape, camera composition | Inspect from player viewpoints across lighting and weather conditions; check navigation and visibility. |
| The character looks stiff, glides or snaps | Animation blending, state machines, root motion, IK, foot planting, interpolation, animation/simulation sync | Play transitions, locomotion, turns and different frame rates. |
| Give each area its own feel but don't build everything by hand | Procedural generation, biome rules, modular assets, seeded variation, world streaming | Inspect varied and reproducible areas, routes, object placements and performance. |
| Let me explore without falling through the map | Collision, walkmesh/navigation mesh, terrain seams, spawn validity, player bounds, traversal constraints | Traverse routes and edge cases in the engine; distinguish static geometry checks from playtests. |
| It feels laggy or unplayable when there's lots going on | Frame pacing, draw calls, LOD, streaming, physics budget, replication, memory, object pooling | Profile dense scenes on relevant hardware; confirm gameplay and visual quality remain acceptable. |
| Multiplayer feels unfair or out of sync | Client prediction, authoritative server, replication, reconciliation, latency, anti-exploit checks | Test representative client interactions and network conditions. |
| There's no reason to keep playing / things cost too much | Game loop, progression, goals, rewards, sinks/sources, pacing, economy balancing, onboarding | Test meaningful player journeys; measure actual progression and affordability based on current systems. |
| Players don't know what to do next | Signposting, tutorial, quest/objective design, affordances, environmental cues, accessibility | A new player understands the next action from the game itself. |

## 3D art, CAD and physical builds

Useful capabilities to discover: CAD, model inspection, image and visual design, fabrication, prototyping, domain-specific engineering.

| The user might say | Possible technical meaning | Observable outcome |
|---|---|---|
| Make the model look more real | Material properties, PBR textures, roughness, normal maps, scale, lighting, believable imperfections | Inspect render and reference items at appropriate distances. |
| Make it fit exactly into that space | Dimensions, tolerances, clearances, datum geometry, interference checks, manufacturing accuracy | Verify against known dimensions and manufacturing allowances. |
| Clip in, slide on, snap into place | Retention features, snap-fit, dovetail, guide track, compliant mechanisms, flexure | Verify geometry and physical engagement where prototyping is possible. |
| Strong but use less plastic / lighter | Wall thickness, ribs, infill, material, load path, print orientation, stress concentration | Validate for intended loading and process; distinguish estimates from physical testing. |
| Print it without supports or rough edges | Overhangs, bridges, chamfers, orientation, extrusion tolerances, minimum features | Check slicer geometry and estimated support/printability; verify a physical print if requested and possible. |
| I want it editable later | Parametric dimensions, constraints, feature history, editable source format | Modify an important dimension and regenerate the intended model. |
| It must be safe near electricity or heat | Insulation, temperature rating, ingress protection, material compatibility, relevant standards and certified design | Verify authoritative requirements and qualified review where necessary. |

## Video, audio and content

Useful capabilities to discover: video editing, image generation, voice/audio, retention analysis, packaging, scripting, video understanding, media preflight.

| The user might say | Possible technical meaning | Observable outcome |
|---|---|---|
| Make it hook people straight away | Cold open, tension or curiosity gap, first-frame clarity, information pacing | Inspect first seconds on the intended platform; viewer motive is immediately understandable. |
| Make it slick, exciting, viral, less boring | Rhythm, beat synchronization, pacing, visual variation, retention moments, payoff, tightly edited narrative | Replay with audio and visuals; verify cuts communicate the story and build toward a real payoff. |
| The clips should cut together naturally | Edit continuity, match cut, J/L cut, motion continuity, color matching, transitions | Watch through transitions at playback speed; continuity supports the intended style. |
| Loop back to the start smoothly | Seamless loop, audio crossfade, matched end/start composition and motion | Play consecutive repetitions and listen for audible or visible seams. |
| Voice sounds fake, too slow or monotone | Delivery, prosody, pauses, emphasis, vocal timbre, narration speed, loudness | Listen to representative lines and full narration in context; compare approved voice examples if available. |
| Music is drowning the voice / sounds weak | Mixing, ducking, EQ, compression, true peak, loudness normalization, mastering | Compare speech intelligibility and dynamics on representative playback devices. |
| Make text easy to read on my phone | Safe zones, kinetic typography, line breaks, timing, contrast, subtitle legibility | Watch in the actual aspect ratio and check captions against dialogue. |
| The footage looks staged or low quality | Credible footage, motion realism, resolution, upscaling, artifact control, color grade | Review footage and sources against the video's subject and required realism. |
| Make the video work for this channel | Audience fit, topic selection, packaging, retention pattern, format, title and thumbnail | Compare channel evidence and content goals; verify factual claims and asset usage. |

## Stores, marketing and discovery

Useful capabilities to discover: commerce platform, product imagery, brand design, SEO, search and competitor research, writing, conversion and funnel analytics.

| The user might say | Possible technical meaning | Observable outcome |
|---|---|---|
| Looks fake, I want real product photos | Accurate mockups, photographic lighting, product identity, truthful representation, media provenance | Check imagery against the actual product and approved artwork. |
| Make the shop build trust | Clear pricing, real product details, delivery/returns information, social proof when genuine, customer journey | Visitors can understand and assess the purchase without unsupported claims. |
| People leave before buying | Funnel drop-off, checkout friction, cart behavior, page performance, acquisition quality | Inspect available analytics and complete customer journeys; verify the specific bottleneck. |
| Get me found on Google | Search intent, keyword research, technical SEO, indexability, structured data, content relevance | Verify actual page semantics, crawl/index settings and relevant search evidence. |
| I want people to click it | Positioning, value proposition, copy hierarchy, call to action, thumbnail/creative | Validate message and destination relevance against audience and available evidence. |
| Make it look like a proper brand | Brand identity, design tokens, visual language, tone, consistent imagery and copy | Inspect pages and touchpoints using current brand material and audience. |
| Automate orders or customer follow-up | Fulfillment workflow, inventory sync, CRM, triggered messaging, consent, idempotency | Verify expected order states and messaging behavior with approved test data and scope. |
| I need one place for jobs, clients, quotes and invoices | CRM, job pipeline, quotation, invoicing, document generation, status workflow, reporting | Follow a representative customer/job through the requested workflow and verify related totals and records. |

## Data, spreadsheets and research

Useful capabilities to discover: spreadsheets, visualization, statistics, market/literature research, data analysis, file conversion, reporting.

| The user might say | Possible technical meaning | Observable outcome |
|---|---|---|
| Show me what's happening / what matters | KPIs, segmentation, trend analysis, distribution, outliers, visual encoding | Use the correct data and a chart or table suited to the decision. |
| Let me group it by person, month, product or category | Aggregation, pivot table, grouping keys, date bucketing, filters/slicers | Check grouped totals against source data and test changing the category or period. |
| What things go together? | Correlation, association, clustering, confounding, comparison | State the relationship and its limitations using an appropriate method. |
| I need it to calculate automatically | Formulas, references, lookup, named ranges, validation, structured tables, recalculation | Change representative inputs and verify dependent outputs and edge cases. |
| Make the numbers match / tidy this data | Reconciliation, normalization, deduplication, data types, missing values, primary keys | Reconcile against source totals and preserve the original meaning of records. |
| Let me play around with the numbers | Scenario analysis, sensitivity, inputs, parameters, interactive dashboard | Vary inputs and confirm visible outcomes reflect the model. |
| Find the best option for me | Requirements, comparable evidence, weighted criteria, trade-offs, uncertainty | Compare options on the user's actual constraints with current sources when needed. |
| I want a proper report / where did that come from? | Provenance, primary sources, methods, citation, recurring report, reproducibility | Claims link to relevant sources or underlying calculations and distinguish findings from estimates. |

## Writing, documents and education

Useful capabilities to discover: writing style, documents/PDF, presentations, learning design, visualization, subject-specific research.

| The user might say | Possible technical meaning | Observable outcome |
|---|---|---|
| Make it sound like me, less AI, more human | Tone, register, sentence rhythm, audience, idiom, previous approved writing | Compare representative matches while preserving the present message and intent. |
| Make this professional without sounding stiff | Clear structure, concrete language, audience-appropriate register, editorial judgment | Reader can follow and act on the message; claims and commitments are accurate. |
| Explain it like I've never done it | Scaffolding, worked example, mental model, plain-language instruction, cognitive load | Learner can perform or explain the next meaningful step with minimal prerequisite knowledge. |
| I want it interactive / hands-on | Active learning, simulation, practice, feedback, accessible interaction | Test a learner task and feedback loop with representative inputs. |
| Make the slides less wordy / make it presentable | Story structure, legible typography, visual hierarchy, diagrams, speaker notes, consistent layout | Review the rendered pages/slides in intended presentation or print size. |
| Turn these notes into something I can give people | Audience context, document organization, headings, actionables, export/format fidelity | Deliver an audience-ready artifact with sufficient context and working links where needed. |

## Automation, release and operations

Useful capabilities to discover: scheduling and automation, integrations, deployment, repository ops, data sync, browser/computer interaction, documentation.

| The user might say | Possible technical meaning | Observable outcome |
|---|---|---|
| I don't want to do this manually every time | Repeatable workflow, task runner, trigger, scheduler, webhook, configurable script | Run with representative inputs and show correct output; ensure re-runs behave correctly. |
| Keep an eye on it / babysit until finished | Polling, health checks, job completion, bounded retries, error diagnosis | Monitor through the requested completion condition and report verified outcome. |
| I want it to work when I'm away | Background job, cron or scheduled automation, service availability, failure notification | Verify scheduling and execution mechanism in the actual environment as authorized. |
| Put it live / launch it / ship it | Build, release artifact, deployment, environment configuration, provisioning, DNS, publishing | Identify precisely which destination/action is intended and verify deployment at the authorized endpoint. |
| Make updates happen properly whenever I change something | Continuous integration, delivery pipeline, build verification, versioning, environment promotion | Exercise a representative change through the authorized pipeline and distinguish a successful build from a live release. |
| It keeps serving the old version | Cache invalidation, stale process, port ownership, service restart, CDN, build artifacts | Identify running version, restart/update appropriately and inspect the actual served content. |
| Make it work with the rest of my tools | Integration, connector, API, workflow composition, event mapping | Demonstrate the relevant end-to-end handoff under permitted permissions. |
| Make sure I can undo it | Version control, isolated branch, backup, rollback, migration plan, recoverable operation | Demonstrate restoration where feasible and proportional to the change. |

## Security, privacy and reliability

Useful capabilities to discover: security review, current official documentation, secrets handling, access control, regression testing, authorized vulnerability analysis.

| The user might say | Possible technical meaning | Observable outcome |
|---|---|---|
| Make it secure / check for holes | Threat model, authentication, authorization, input validation, dependency review, secrets, attack surface | Examine the in-scope system and reproduce or validate relevant findings using authorized tests. |
| Only the right people should see it | Authorization, least privilege, access scopes, row-level restrictions, tenant isolation | Test both allowed and denied access using appropriate roles. |
| Don't expose my key, passwords or customers' data | Secret management, redaction, logging hygiene, encryption, data minimization | Check relevant storage, execution and outputs for accidental disclosure without printing secrets. |
| Make sure it can't lose anything | Backups, integrity, transactionality, disaster recovery, retry safety, reconciliation | Verify the relevant failure recovery and preservation of records. |
| Is this actually safe to do? | Domain requirements, failure modes, permissions, current standards, risk evaluation | Verify consequential claims with authoritative sources and identify what requires qualified testing. |

## Combining meanings across domains

“Polish it” can describe visual fidelity, user experience, copy, operational completeness, media mastering, or multiple aspects. Inspect the artifact and user's earlier feedback before selecting work. “Make it faster” may refer to response time, FPS, video pacing, staff workflow, startup, loading, or a physical mechanism. Identify what the user experiences as slow and evaluate that path. “Make it realistic” may mean visual realism, physical behavior, believable dialogue, correct product details, or evidence-based simulation.

For unfamiliar domains, look up the task's established terminology and applicable requirements. Use the resulting vocabulary to discover relevant project capabilities and check the outcome. A phrase match alone never justifies adding an unrelated feature, changing a project architecture, or adopting another project's choices.
