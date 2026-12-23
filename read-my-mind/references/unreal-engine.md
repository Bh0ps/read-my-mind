# Unreal Engine specialist reference

Use the [performance guide](game-performance.md) to link the reported moment to an Unreal Insights trace, an experiment and an equivalent packaged-build check.

For player-facing UMG or CommonUI, first apply [the HUD decision test](game-huds.md) and choose a real gameplay source. Keep debug strings, raw vectors and performance counters out of the default player view. Inspect ownership across possession changes and check both editor play and the intended build where available.

Use this guide if the current project uses Unreal Engine or the user requests Unreal-specific advice. Translate everyday descriptions into the engine systems that can solve the problem, then demonstrate the intended experience. The [game development expert guide](experts/games.md), [game-art style reference](art-styles.md) and [UI style reference](ui-styles.md) supply design direction across engines. Use the existing project's systems wherever possible.

For focused work, find the relevant section by its heading. Project discovery and gameplay ownership establish architecture. Blueprint/C++ and controls covers interactions, physics, AI and GAS. Multiplayer covers replicated and persistent state. Stylish game HUDs covers UMG and CommonUI. Game art covers materials, lighting, rendering and world building. Animation, VFX and audio covers moment-to-moment feedback. Debug, optimize, test and package covers native verification and release builds.

## Start with the actual Unreal project

- Identify the `.uproject`, its `EngineAssociation`, required plugins, enabled modules, target platform, source-control status and installed editor/build toolchain. A custom engine association may be an identifier rather than a version string; inspect the matching engine installation and build metadata. Select that version in Epic's documentation. These references use UE5 terminology and were checked against Epic's UE5 documentation in December 2026.
- Inspect relevant `Config/Default*.ini` files, `Source/` and `Plugins/` modules, and `Content/` assets. Locate startup map, GameMode, Pawn, input and menu entry points in project settings and applicable map overrides. Inspect class defaults and Blueprint children because they can override C++ defaults. One File Per Actor projects may also contain externally stored actor packages.
- Establish genre, camera, scale, input devices, player count, hardware tier, performance target and art direction. A mobile game, PC multiplayer shooter and small single-player walking simulator have different requirements.
- Discover actual Unreal Editor access, enabled editor-scripting capabilities, existing automation, build targets and source workflows before promising asset operations. `.uasset` and `.umap` are serialized binary packages. Use Unreal Editor or a supported version-compatible asset API to edit/rename them, preserving asset references and using the engine's redirector workflow where needed. Unreal Python is an editor-side automation capability when enabled. Runtime gameplay uses the project's supported Blueprint/C++ systems.
- C++ projects commonly use Unreal Build Tool (UBT), Unreal Header Tool (UHT), an editor target, and `*.Build.cs` module declarations. Keep reflected types, compile dependencies and module boundaries consistent. Live Coding can accelerate iteration, but structural/reflected-type or constructor default changes deserve a normal editor restart and clean compile if needed.
- Respect the project's Git or Perforce workflow. Keep binary assets, config and source under the appropriate source control, with large-file handling/locking if configured. DerivedDataCache and ordinary generated build/editor intermediates are regenerable; preserve unique saved work, settings and assets. Upgrade engine versions, enable plugins or migrate project structure only when the task requires that change and the user has authorized it.

**Editor map.** Content Browser/Drawer finds reusable assets; World Outliner shows actors in the selected level; Details exposes the selected object's properties; Viewport previews geometry and lighting; Blueprint/Material/Niagara editors change specific assets; Output Log, Message Log and debuggers expose failures. Switch to Play In Editor (PIE) to exercise actual gameplay. Use screenshots from the project's running view as visual evidence.

Sources with editor examples: [Gameplay Framework](https://dev.epicgames.com/documentation/en-us/unreal-engine/gameplay-framework-in-unreal-engine), [C++ and Blueprints](https://dev.epicgames.com/documentation/en-us/unreal-engine/cpp-and-blueprints-example), [Blueprint best practices](https://dev.epicgames.com/documentation/en-us/unreal-engine/blueprint-best-practices-in-unreal-engine), [source control in the editor](https://dev.epicgames.com/documentation/en-us/unreal-engine/using-source-control-in-the-unreal-editor), [Live Coding](https://dev.epicgames.com/documentation/en-us/unreal-engine/using-live-coding-to-recompile-unreal-engine-applications-at-runtime).

## Where gameplay belongs

Choose the object according to its lifetime, ownership and responsibility. In multiplayer, determine where the authoritative value lives and how clients observe it. The HUD displays gameplay state and sends player intent to the appropriate owner.

| Plain English | Unreal concept | What it is and where it belongs |
|---|---|---|
| “The game world and its rooms” | World, Level, Map | A world is the running environment. Levels contain actors; a map is the corresponding saved level asset. Streaming can assemble multiple pieces. |
| “An object I can put in the world” | Actor (`AActor`) | Spawnable/placeable gameplay entity, for example a door, collectible or projectile. |
| “Give the same ability to several kinds of objects” | Actor Component (`UActorComponent`) | Composable behavior or state such as health, inventory or interaction. `USceneComponent` also supplies a transform; mesh/collision components have spatial representations. |
| “The thing the player controls” | Pawn, Character | Pawn is possessable. Character is a Pawn specialization with a skeletal mesh, capsule and Character Movement Component suitable for many humanoid movement systems. |
| “Controller and character are different” | PlayerController, AIController, possession | The controller directs its current Pawn. A controller can survive a Pawn's death and possess a replacement. AIControllers direct AI-controlled Pawns. |
| “Rules for joining, winning and respawning” | GameMode / GameModeBase | Defines session/match rules and spawning on the server in networked play. |
| “Everyone should see the team score” | GameState | Shared match state, replicated where applicable. |
| “Keep a player's score when they respawn” | PlayerState | Player-specific session state independent of a particular Pawn, with relevant replication. |
| “Keep choices while changing levels” | GameInstance, Subsystem | GameInstance lives across ordinary map loads, independently on each machine; subsystem classes provide managed services with explicit lifetimes (e.g. game-instance or local-player). |
| “Keep progress after quitting” | SaveGame | Serialize the intended save fields and stable identifiers. Store slot/version and migration rules. Use asynchronous writes for larger saves during play. A multiplayer backend may separately own durable account data. |
| “Make a reusable template” | Blueprint Class, class defaults | Reusable class with configured properties, components and behavior; instances share class semantics while retaining per-instance overrides. |
| “Different items with tunable prices and stats” | Data Asset, Data Table | Put design data in assets or structured rows so balancing can change without rewriting feature code. A Primary Data Asset and Asset Manager can identify and load assets explicitly when useful. |

```mermaid
flowchart LR
    PC[PlayerController / player input] -->|possesses| P[Pawn / Character]
    P --> C[Gameplay components]
    G[GameMode / server rules] --> GS[GameState / shared session data]
    G --> PS[PlayerState / player session data]
    PS --> W[Local HUD and menus]
    GS --> W
    C --> W
    GI[GameInstance / managed services] --> S[SaveGame or approved persistence service]
```

This simplified map shows responsibility and display dependencies. Networked data paths, object ownership and replication must be implemented for the actual project classes.

Sources: [Gameplay Framework and class diagram](https://dev.epicgames.com/documentation/en-us/unreal-engine/gameplay-framework-in-unreal-engine), [SaveGame](https://dev.epicgames.com/documentation/en-us/unreal-engine/saving-and-loading-your-game-in-unreal-engine), [Asset Management](https://dev.epicgames.com/documentation/en-us/unreal-engine/asset-management-in-unreal-engine).

## Blueprint, C++ and responsive controls

| Choose | Appropriate use | Look for during implementation |
|---|---|---|
| Blueprint visual scripting | Event-driven actions, UI, level interactions, early prototypes, tuning and exposed designer behavior. | Reusable class graphs, typed functions, variables of appropriate scope, clear data flow, named events and lifecycle. |
| C++ | Shared native systems, reusable base classes, performance-sensitive hot paths identified by measurement, integration requiring native API or deterministic tests. | Modules, reflected `UCLASS`, `UPROPERTY`, `UFUNCTION` where required, ownership and lifetime, Blueprint exposure only where useful. |
| Hybrid | Stable gameplay rules in C++ with Blueprint children configuring art, tuning and interaction. | Compile the base code and affected child assets; test actual overridden properties and defaults. |
| Blueprint Interface | Different actors support a shared operation such as Interact. | Interface message/return contract and valid target. |
| Event Dispatcher / delegate | Notify subscribed presentation, audio or systems when a value changes. | Subscribe/unsubscribe through object lifetime; initial state, subsequent updates, respawn and teardown. |
| Level Blueprint | Script specific to a particular map, e.g. a one-off cinematic triggered there. | Keep repeated door, pickup and enemy behavior in classes/components that can be used across maps. |
| Event Tick | A recurring per-frame update when the behavior genuinely requires it. | Profile expensive queries, repeated allocations and loops; use event callbacks, configurable timers or the appropriate component update where feasible. |

In modern UE5 Enhanced Input workflows, an **Input Action** represents an intent (move, jump, aim), a **Mapping Context** connects keys and device inputs to those actions, a **Modifier** shapes raw values (e.g. dead zone), and a **Trigger** defines activation conditions (e.g. hold). The local-player subsystem activates contexts. Mouse, keyboard, controller and touch should drive the same intended action where relevant. Establish context priority and lifecycle for gameplay, driving, inventory, pause and rebinding. Use appropriate trigger phases for one-shot and held actions; test both press and release, controller switching, focus changes and respawn.

| User says | Gameplay implementation vocabulary | What to see or measure |
|---|---|---|
| “Movement is floaty” | Character Movement Component, acceleration, braking, ground friction, gravity scale, air control, jump velocity, input response | Capture start/stop distance, jump arc/time, air steering and landing at a fixed scenario. Try representative frame rates; distinguish animation lag from movement. |
| “I want movement to feel smooth” | Camera spring arm, camera lag, animation Blend Space, Animation Blueprint state machine, transitions, root motion where appropriate | Follow camera clearance near walls, turn timing, speed-to-pose correspondence and controller response. Camera smoothing can reduce responsiveness if overused. |
| “Let me pick up or use things” | Trace (line/sweep), collision channel, overlap, interface, prompt widget | Test range, obstruction, highlight, successful interaction, alternate objects and multiplayer contention. |
| “Make the door or moving platform work” | Transform, Timeline/curve, events, overlaps, collision actor/component, state | Open/close or move through intended cycle; test reverse, block, save/reload and reset where expected. |
| “Physical objects should bounce or fall” | Chaos physics, rigid body, collision shape, mass, friction, restitution, impulse and constraint | Inspect collision shapes/contacts and correct body simulation. Exercise fast movement and small objects. |
| “The enemies need to find me and react” | NavMeshBoundsVolume, navigation mesh, AIController, Behavior Tree/Blackboard where appropriate, perception, StateTree if already selected | Observe route reachability, losing/reacquiring target, decisions, patrol, obstacle recovery and many-agent performance. |
| “My cars should be heavier and grippier” | Chaos Vehicles where the project uses it, wheel/suspension setup, mass/center of mass, friction/traction, steering and braking | Measure the same acceleration, braking, high-speed turn and rough-surface scenarios. Identify simulation model before tuning. |
| “Give each character powers, damage and cooldowns” | Gameplay Ability System (GAS) or existing gameplay components and data | Choose based on complexity and project convention. Check cancellation, resource spend, cooldown, stacking and the authoritative outcome. |

Prefer the established Character Movement Component in projects already using it. Evaluate other movement systems against the project needs and the engine version's maturity/support status. Test movement on intended platforms and network modes before an architecture change.

Sources with diagrams and examples: [Enhanced Input](https://dev.epicgames.com/documentation/en-us/unreal-engine/input-overview-in-unreal-engine), [movement components](https://dev.epicgames.com/documentation/en-us/unreal-engine/movement-components-in-unreal-engine), [Mover and Character Movement comparison](https://dev.epicgames.com/documentation/en-us/unreal-engine/comparing-mover-and-character-movement-component-in-unreal-engine), [collisions](https://dev.epicgames.com/documentation/en-us/unreal-engine/collision-in-unreal-engine---overview), [traces](https://dev.epicgames.com/documentation/en-us/unreal-engine/traces-in-unreal-engine---overview), [navigation system](https://dev.epicgames.com/documentation/en-us/unreal-engine/navigation-system-in-unreal-engine), [behavior trees](https://dev.epicgames.com/documentation/en-us/unreal-engine/behavior-trees-in-unreal-engine), [Chaos Vehicles](https://dev.epicgames.com/documentation/en-us/unreal-engine/chaos-vehicles).

### Ability-heavy gameplay and GAS

If the game already uses GAS, or has enough interacting abilities, status effects, resources and networked activation to benefit from it, understand its existing data model before implementing another feature. A small door interaction or simple single-player pickup may need only a component and events.

| GAS term | Plain meaning and practical role |
|---|---|
| Ability System Component (ASC) | Manages granted abilities, activation, attributes, effects and gameplay tags for an Actor. Select the owner with the needed lifetime and multiplayer ownership. |
| Gameplay Ability | Coordinates an action such as a dash, attack, heal or spell. Configure activation conditions, cancellation, completion and cost. |
| Gameplay Attribute / Attribute Set | Gameplay values such as health, stamina and damage parameters, with their associated rules. |
| Gameplay Effect | Defines a change, e.g. spending stamina, applying a timed buff or cooldown, or granting relevant tags. |
| Gameplay Tag | Hierarchical gameplay state labels, e.g. `State.Stunned` that abilities can require/block according to actual project conventions. |
| Gameplay Cue | Presentation feedback such as an impact sound or spark. Keep authoritative results in the gameplay systems. |
| Gameplay Ability Task | Coordinates asynchronous behavior within the ability (e.g. waiting for an event or animation). |

Example design for a dash. Player triggers the input action, ability checks restrictions and available stamina, commits cost/cooldown and requests movement using the project's movement system, presentation shows motion/audio and cooldown, then the action ends or cancels according to the real rule. In a network game, the server verifies gameplay outcomes, and prediction/correction policy must match the mechanic. Cover insufficient stamina, stun, interruption, respawn and repeat activation. Inspect comparable project abilities first; Lyra is a reference for modular multiplayer patterns when relevant, with additional complexity that may exceed a smaller game's needs.

Sources: [Understanding GAS](https://dev.epicgames.com/documentation/en-us/unreal-engine/understanding-the-unreal-engine-gameplay-ability-system), [Gameplay Ability reference](https://dev.epicgames.com/documentation/en-us/unreal-engine/using-gameplay-abilities-in-unreal-engine), [Lyra abilities](https://dev.epicgames.com/documentation/en-us/unreal-engine/abilities-in-lyra-in-unreal-engine).

## Multiplayer and persistent state

- Establish whether the design needs local co-op, listen server, dedicated server or single-player. Plan session lifecycle, latency assumptions, player count and ownership model. Use the project's existing networking and session stack.
- Unreal's usual network model holds authoritative gameplay state on the server. Replicate explicitly selected state to relevant clients. RPCs are messages to another network endpoint under Unreal's ownership rules. Use them for intended requests/events, and replicate persistent state for joining/rejoining players. Client-side presentation can react to events and predict movement or abilities where the system supports it, with server decisions as the source of truth.
- Keep state ownership clear for currency, inventory, health, cooldowns and progression. Check action preconditions on the correct owner. Model authoritative changes, retry-safe outcomes and reconnect/reset behavior before wiring the HUD. A local SaveGame is useful for single-player progress or local preferences; multiplayer service-owned data should use the existing persistence and account model.
- Control replication frequency/relevance and use existing networked movement technology. Use available network emulation to test latency and packet loss, and separate clients to test host/remote behavior, join-in-progress, respawn, reconnect, conflicting interactions and duplicate requests. A listen-server host testing alone can hide authority or ownership mistakes. Dedicated servers may require different build targets and dependencies.

Sources: [Networking overview](https://dev.epicgames.com/documentation/en-us/unreal-engine/networking-overview-for-unreal-engine), [multiplayer quick start](https://dev.epicgames.com/documentation/en-us/unreal-engine/multiplayer-programming-quick-start-for-unreal-engine), [Play In Editor multiplayer](https://dev.epicgames.com/documentation/en-us/unreal-engine/play-in-editor-multiplayer-options-in-unreal-engine).

## Stylish game HUDs and interactive menus

In Unreal, UMG (Unreal Motion Graphics) is the user-facing visual widget system built on Slate, and a **Widget Blueprint** defines the hierarchy, styling and logic of reusable widgets. A **Widget Component** places a widget in the world or shows a screen-space projection. **CommonUI** is an optional UI plugin for cross-platform screens, consistent styles, layered menu navigation and input routing. Inspect project versions/settings before adopting it.

| User intent | Unreal implementation direction | Inspect visually and in use |
|---|---|---|
| “Cool HUD that's always there” | Screen-space User Widget, layout hierarchy, anchors, alignment and DPI scale | Health/ammo/objectives visible over bright and dark scenes; unobstructed aim/racing view; no clipping or overlap at intended aspect ratios. |
| “3D screen or floating health bar” | Widget Component (World or Screen space), distance/visibility policy | Perspective, occlusion if World space, readable size, interaction range and performance with multiple actors. |
| “Bubbly or tactile UI” | Rounded brush/margin or authored UI texture, material/gradient, restrained bevel and shadow, reusable buttons and widget animations | Press/hover/focus/disabled feedback, consistent depth/light direction, readable icons and sufficiently sized input targets. |
| “Futuristic or military HUD” | UMG reticles, data layers, iconography, high contrast, optional diegetic display, relevant animation/material effects | Information priority, color-independent status and immediate threat/goal readability. Avoid visual noise during fast action. |
| “All the menus feel like one professional game” | Shared reusable User Widgets, style assets or CommonUI, screen stack and input routing | Tab/menu flow, current focus, back/confirm actions, dynamic input glyphs, paused state and gameplay input restoration. |
| “Let me select and move inventory items” | Reusable slot/entry widget, ListView/TileView where appropriate, drag and drop operations, selection/focus state | Real item data, empty and full slots, equip/unequip, invalid drop, controller alternative and state updates. |
| “Show damage numbers, progress and cooldowns” | Event-driven UMG updates, percent/text mapping, animation, optional world widgets | Values synchronized with actual gameplay, reset correctly after respawn, readable at a glance and update only as necessary. |
| “Support my TV and ultrawide monitor” | Anchors, containers with layout rules, alignment, Safe Zone, DPI scaling curve, scalable typography, input focus | Check letterboxed/ultrawide, compact and target TV sizes; account for reserved edges, localization, gamepad navigation and text size. |

Prefer layout containers and reusable widgets to fixed absolute pixel positions. Store underlying game state with its gameplay owner. Display the initial snapshot and subscribe to state changes; avoid repeatedly traversing the world or executing expensive binding logic every frame. For many rows, use list virtualization when appropriate. Inspect Slate/UMG invalidation, widget lifetime, hidden panels, overdraw and expensive materials before optimizing. Use the [UI style reference and visual examples](ui-styles.md) to agree style details and then implement the matching stateful components.

Sources with visual examples: [UMG best practices](https://dev.epicgames.com/documentation/en-us/unreal-engine/umg-best-practices-in-unreal-engine), [UMG optimization](https://dev.epicgames.com/documentation/en-us/unreal-engine/optimization-guidelines-for-umg-in-unreal-engine), [Widget Components](https://dev.epicgames.com/documentation/en-us/unreal-engine/widget-components-in-unreal-engine), [CommonUI quickstart](https://dev.epicgames.com/documentation/en-us/unreal-engine/common-ui-quickstart-guide-for-unreal-engine).

## Game art, towns, worlds, lighting and rendering

Choose technical settings that match the approved art direction and hardware target. A stylized minimal game can benefit from simple lighting and carefully authored geometry; high-detail environments may benefit from advanced rendering/streaming features. Prototype with an actual camera, scale and game movement before spending on high fidelity.

| User says | Unreal term and role | Visual inspection or measurable check |
|---|---|---|
| “I want clothing, buildings and characters that look right” | Static Mesh (non-deforming), Skeletal Mesh (rig/deformation), Skeleton, Physics Asset, LOD | Real silhouette, correct scale and orientation, believable deformation and collision. Inspect models close and at gameplay distance. |
| “Metal should look metal, wet surfaces should shine” | PBR Material, Base Color, Metallic, Roughness, Normal, Ambient Occlusion, Emissive; Material Instance for variants | Compare rough and smooth samples in target lighting. Check maps' color spaces and material slots. Emissive controls visible emission; use lighting appropriate to actual illumination. |
| “Give the scene bounced light and believable reflections” | Lumen global illumination and reflections if supported, other lighting/reflection methods where appropriate | Compare indoor/outdoor transitions, indirect color, dark corners, reflectivity, moving lights and GPU cost. |
| “Huge high-detail landmarks without obvious popping” | Nanite virtualized geometry on supported meshes/platforms, traditional LODs or alternate geometry elsewhere | Inspect silhouette/dense geometry at close/far ranges, memory, streaming, material support, collision and frame time. Nanite has rendering limitations and does not remove all optimization needs. |
| “Make shadows softer and detailed” | Virtual Shadow Maps (VSMs) or configured shadow method, directional/point/spot light properties | Check moving shadows, distances, foliage, thin geometry, acne/aliasing and GPU cost. |
| “Make the composition cinematic” | SkyAtmosphere, Directional Light, Sky Light, Volumetric Fog/Cloud, Post Process Volume, exposure and color grading | Verify contrast/readability day/night, scene depth, transitions and sensible exposure; keep art direction consistent across maps. |
| “Fill the world with trees, rocks and grass” | Foliage, Instanced Static Mesh (ISM), Hierarchical ISM, PCG (Procedural Content Generation), culling and streaming | Check density, variation, routes, collision, authored points of interest, repeated asset cost and build/runtime limits. |
| “A big world should load as I travel” | World Partition, streaming sources and cells, Data Layers, HLOD groups | Travel through boundaries; test spawn, backtracking and fast movement, unloaded references, long-distance views and memory. Smaller scenes may use simpler levels. |
| “Landscape with paths, rivers and mountains” | Landscape heightfield, sculpting, materials/layers, spline tools, collision and navigation | Verify slope traversal, route gradients, riverside edges, vehicle clearance, seams and terrain performance. |
| “The picture's blurry, noisy or jagged” | Anti-aliasing (e.g. TAA, TSR, FXAA, MSAA where supported), screen percentage, texture mipmaps, shader/material quality | Inspect motion, thin edges, UI readability, temporal ghosting, streaming and the actual target resolution/frame time. |

For material style, start with a small material library. Parameterize colors and surface response with material instances. Choose texture resolution and mesh detail for the actual camera; evaluate shader complexity, translucent overdraw and asset memory. Import source art with matching units and axis conventions. Unreal default distance units are centimeters; establish project-specific scale before laying out collisions and gameplay. Use the engine-supported asset import pipeline and check authored pivots, UVs, material slots, skeletons and texture color space. Confirm licensed source assets and reimport behavior.

World Partition automatically streams spatial areas when configured. Data Layers can organize editor work or enable runtime variations. HLODs can represent clusters at distance; they require generated artifacts and real camera checks. PCG can populate objects from authored constraints; it still needs routes, placement rules, gameplay clearance and hand-authored landmarks. Avoid tool-driven density that conflicts with the player's experience.

Lumen, Nanite, VSMs, ray tracing and upscaling depend on hardware, rendering path and engine version. Verify platform documentation, feature status and shader compatibility. A standard mobile forward/deferred path has different feature support from desktop rendering. Use explicit scalability tiers/device profiles where appropriate instead of assuming editor quality settings represent the packaged target.

Official diagrams and visual references: [Material Inputs](https://dev.epicgames.com/documentation/en-us/unreal-engine/material-inputs-in-unreal-engine), [FBX skeletal mesh pipeline](https://dev.epicgames.com/documentation/en-us/unreal-engine/fbx-skeletal-mesh-pipeline-in-unreal-engine), [Nanite](https://dev.epicgames.com/documentation/en-us/unreal-engine/nanite-virtualized-geometry-in-unreal-engine), [Lumen](https://dev.epicgames.com/documentation/en-us/unreal-engine/lumen-global-illumination-and-reflections-in-unreal-engine), [Virtual Shadow Maps](https://dev.epicgames.com/documentation/en-us/unreal-engine/virtual-shadow-maps-in-unreal-engine), [post-process effects](https://dev.epicgames.com/documentation/en-us/unreal-engine/post-process-effects-in-unreal-engine), [World Partition](https://dev.epicgames.com/documentation/en-us/unreal-engine/world-partition-in-unreal-engine), [PCG with World Partition](https://dev.epicgames.com/documentation/en-us/unreal-engine/using-pcg-with-world-partition-in-unreal-engine), [mobile renderer feature reference](https://dev.epicgames.com/documentation/en-us/unreal-engine/rendering-features-reference), [scalability options](https://dev.epicgames.com/documentation/en-us/unreal-engine/scalability-reference).

## Animation, VFX and audio that support game feel

| Effect the user wants | Unreal concept | Demonstrate it |
|---|---|---|
| “Character movement should blend naturally” | Animation Blueprint, animation state machine, Blend Space, transitions and animation layers | Capture idle/walk/run/turn/jump transitions at different speeds and inputs. Watch foot sliding and abrupt poses. |
| “The character should grab or step on things accurately” | IK (inverse kinematics), Control Rig, IK Rig/Retargeter, Motion Warping where suitable | Check contact alignment during interaction, terrain, target variations, retargeting and animation timing. |
| “Attack animation and damage should line up” | Animation Montage, Notify/Notify State, ability or combat event | Test impact timings, cancellation and repeated use. Keep the actual damage decision in gameplay code/authority. |
| “Make hits and explosions really punchy” | Niagara System/Emitter, particle modules and parameters, camera shake, transient material/lighting feedback | Compare onset, duration, direction and intensity against the action. Preserve important player visibility and frame time; offer motion/effect preferences where appropriate. |
| “Vehicles and machines should sound alive” | Sound Wave assets, Sound Cue or MetaSound, parameter-driven audio, attenuation, occlusion, spatialization, audio components and mixing | Test speed/load or action parameters, transitions, distance, direction and clipping. Compare repeated events and sound accessibility/settings. |
| “Music should respond to danger or travel” | Music layers, game-state events, Audio Mixer/MetaSounds or existing project music middleware | Confirm state changes and transitions without sudden clicks, repetition fatigue or masking critical cues. |
| “Make the intro scene cinematic” | Level Sequence in Sequencer, keyframes, camera cuts and event hooks | Verify start/end, skipping, player/input handoff, audio timing and replay/reset. Keep real gameplay state consistent. |

Begin with player action and its feedback, then enhance the timing through animation, sound and effects. A short responsive animation/VFX/audio combination can communicate impact better than a long cinematic interruption. Verify gameplay and effects in a running scene at common hardware settings. For accessibility, consider reduced motion/flashes, captioning and a visual equivalent for important audio cues.

Sources and visual examples: [Animation Blueprints](https://dev.epicgames.com/documentation/en-us/unreal-engine/animation-blueprints-in-unreal-engine), [Control Rig in Animation Blueprints](https://dev.epicgames.com/documentation/en-us/unreal-engine/control-rig-in-animation-blueprints-in-unreal-engine), [Motion Warping](https://dev.epicgames.com/documentation/en-us/unreal-engine/motion-warping-in-unreal-engine), [Niagara overview](https://dev.epicgames.com/documentation/en-us/unreal-engine/overview-of-niagara-effects-for-unreal-engine), [MetaSounds](https://dev.epicgames.com/documentation/en-us/unreal-engine/metasounds-the-next-generation-sound-sources-in-unreal-engine), [Sequencer](https://dev.epicgames.com/documentation/en-us/unreal-engine/cinematics-and-movie-making-in-unreal-engine).

## Debug, optimize, test and package

| Task | Tool or entry point | Evidence and limitations |
|---|---|---|
| Check visible functionality | PIE, standalone game, Simulate In Editor, editor logs | Use real spawn, UI and gameplay input. Simulate mode has a different interaction path from possessing the player character. |
| Diagnose Blueprint/C++ behavior | Output Log, Blueprint debugger, breakpoints/watch values, native debugger, visual traces | Capture failing scenario and state owner; compile and retest actual affected graphs and code. |
| Determine why frame rate is poor | `stat unit`, `stat gpu` where available, Unreal Insights Timing Insights, relevant engine profile views | Compare representative CPU/game thread/render/GPU timings. 60 FPS means about 16.7 ms/frame, 30 FPS about 33.3 ms/frame; use the project's actual target. |
| Measure asset/scene cost | GPU profiling/visualizers, render-complexity views, memory and asset-size tools, Insights traces | Find the limiting workload, e.g. shadow updates, translucent overdraw, streaming, texture memory or game-thread work. Record comparable baseline and after. |
| Detect regressions | Automation Test Framework, Functional Testing, low-level tests, Gauntlet if applicable | Use established project tests and add targeted coverage for failure paths where it matters. Record what was exercised. |
| Verify network game | PIE client/server windows, standalone multi-process runs, network emulation, appropriate target build | Test separate clients, network conditions, session lifecycle and state ownership. Single-process PIE can conceal timing/lifecycle issues. |
| Prepare a playable executable | UBT build, cook, stage, package through Platforms/Project Launcher or UAT (`BuildCookRun`) using project scripts | Code builds for target, content cooks to target formats, runnable files are staged and packaged. Run the exact produced build, check map/default class setup, assets, saves, input and representative gameplay. |

**Profile-first workflow.** Reproduce the problem on the intended map/route, capture frame time and resource evidence, isolate the bottleneck, make a measurable targeted change, rerun the same scenario and verify visual/gameplay quality. Example decisions: GPU shadow cost suggests evaluating light counts, shadow ranges or VSM cache behavior; game thread cost from a repeated Blueprint traversal suggests event-driven state; memory pressure suggests asset references, streaming or texture budgets. Tune using representative measurements and keep quality tiers appropriate.

**Packaging trade-offs.** Inspect the project's build configuration (Development for useful diagnostics, Shipping for release behavior), target platform, SDK/toolchains, maps and cooking rules, plugin/dependency support, settings and asset loading. Development and Shipping may differ in diagnostics/console capabilities and optimization. Epic documents additional source-build and platform-access prerequisites for console packaging. Mobile and XR need real target hardware performance and input checks. Building, cooking, packaging and public deployment are separate actions; package locally or prepare a release when requested, and obtain authorization for external distribution. Report actual build logs, output path and tested platform. If the editor, required SDK or device is unavailable, state which static checks, compilation or native playtests were possible.

Sources: [In-editor testing](https://dev.epicgames.com/documentation/en-us/unreal-engine/ineditor-testing-play-and-simulate-in-unreal-engine), [Unreal Insights](https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-insights-in-unreal-engine), [Automation Test Framework](https://dev.epicgames.com/documentation/en-us/unreal-engine/automation-test-framework-in-unreal-engine), [Lumen performance guide](https://dev.epicgames.com/documentation/en-us/unreal-engine/lumen-performance-guide-for-unreal-engine), [Packaging Projects](https://dev.epicgames.com/documentation/en-us/unreal-engine/packaging-your-project).

## Apply this to a real request

**User:** “Make me a cool Unreal steampunk exploration game with tools you can pick up, a bubbly HUD and nice lighting.”

- Inspect or establish the actual project and target. Interpret the fantasy (explore an industrial world with satisfying interactable discoveries) and read the appropriate art/UI reference.
- Produce a representative playable area. Use a Pawn/Character and existing input, interaction trace/interface and inventory state. Add an original visual direction using brass/copper materials, bounded atmospheric lighting, readable composition and recognizable interactable affordances. Route item state changes into reusable HUD widgets.
- A small prototype might use Blueprint classes and a simple inventory component with event-driven presentation; advanced ability, replication or world streaming systems should correspond to a real requirement. If existing systems already provide them, integrate there.
- Test the player's full journey (spawn, movement, observe affordance, pick up/use tool, HUD update and explore onward) in the engine. Check input, viewports, performance and clarity with real examples. A screenshot demonstrates visual fidelity, while the actual playtest establishes that interactions and feedback work.
- Explain the implementation to the user in everyday language and include a gameplay capture or screenshots when available, concrete observed results and unresolved checks. Deliver the agreed playable feature or artifact through its normal project entry point.
