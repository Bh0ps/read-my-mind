# Game HUD design and illustrated technical reference

Use this guide when a player asks for a game to look polished, professional, stylish, modern, immersive, competitive, minimal, colorful, tactical, retro, 3D, cartoon-like or readable, or asks for a HUD, crosshair, minimap, weapon wheel, scoreboard, skill bar, in-game controls or other interface.

Open the [Game HUD Atlas](../assets/game-hud-atlas.html) for 15 full-screen visual directions and 48 searchable technical illustrations; the accompanying pictures are included below. The diagrams are original UI schematics over game-like environments, so you can examine interface hierarchy without assuming a particular engine or proprietary game design. The illustrated values and states are examples. Implement actual behavior through the current project's game state.

## What the agent should do with a vague HUD brief

1. Establish genre, camera perspective, gameplay loop, player audience, device(s), input types, art direction, and the gameplay decisions that need support. Use prior approved UI examples and current project assets if available. If the user uses a vague reference such as “AAA,” identify actual craft choices (contrast hierarchy, spacing, readability, motion and consistent components) and provide design evidence before extending the interface.
2. Separate visual style, interaction/layout, presentation mode, game state, audio and motion. A clay-style farming HUD and a tactical shooter HUD differ in these choices. The chosen art style alone does not determine the information hierarchy. Use the [general UI style guide](ui-styles.md) and [world art styles](art-styles.md) to coordinate aesthetics.
3. List the decisions the player takes every few seconds, every encounter, every session and during pause. Put urgent health, threats and current action information at a predictable glance location. Reveal objectives, secondary stats and detailed descriptions contextually or in deeper menus. Reserve the playfield, aim point or timing area for play.
4. Name and show a small set of matching HUD specimens and the specific technical details the user may be describing. State which visuals, components, information hierarchy and material behavior fit the goal. Adapt the sample to the game's real mechanics. If two substantially different directions remain plausible and hard to reverse, offer concise visual alternatives; otherwise make a reasonable, reversible design choice and continue.
5. Compose a small HUD prototype or vertical slice on an actual gameplay background, then test in play. Implement a coherent icon family, spacing, typography, functional color, states and restrained transitions. Turn the approved prototype into reusable game UI components and event-driven updates. Do not equate an attractive mockup with a working HUD.

## Choose the presentation approach

HUD is short for heads-up display: information the player accesses during active gameplay without opening a separate full-screen menu. Presentation approaches can be combined within a game.

- **Screen-space overlay:** interface attached to the viewport, commonly scores, health, ammo and interaction controls.
- **Diegetic display:** an interface visible within the game fiction, such as a vehicle's instrument cluster or equipment's oxygen display.
- **Spatial display:** information at a world location, even when it is a player-facing overlay such as a marker over an NPC.
- **Meta representation:** a game-state visualization outside the physical fictional environment, such as a screen-edge injury cue.

Use the pictures for these four terms below and choose by task utility, not immersion as an abstract target. Fagerholt and Lorentzon's thesis describes these presentation categories. A 2018 comparative FPS study found different benefits for different information types, including better performance with an overlay for health and with spatial/diegetic displays for ammunition in its tests; this suggests evaluating each cue for actual decisions rather than copying one approach everywhere. [Fagerholt and Lorentzon, Beyond the HUD](https://publications.lib.chalmers.se/records/fulltext/111921.pdf), [Comparative game HUD study, 2018](https://research.monash.edu/en/publications/an-empirical-comparison-of-first-person-shooter-information-displ/)

## Fifteen visual directions

Each visual is a full sample. Select the genre-relevant components, then combine with the project's visual direction and playtest results. All screenshots in this guide are authored illustrative specimens.
### Tactical / mil-spec shooter

[![Original Tactical / mil-spec shooter HUD mockup](../assets/game-huds/style-tactical-shooter.png)](../assets/game-huds/style-tactical-shooter.png)

- Best fit: High-stakes FPS with stealth or small-squad combat.
- Visual construction: Restrained desaturated metals, slim edged panels, precise monospaced numbers and one indicator accent. Reserve the aim and cover area.
- Components: Compass; squad health; ammunition; interaction prompt; sparse objective tracker.
- Verify: Current ammo vs reserve, stance and damage direction change immediately; reveal objectives contextually. Let players adjust reticle and HUD scale.

### Competitive / esports arena

[![Original Competitive / esports arena HUD mockup](../assets/game-huds/style-competitive-arena.png)](../assets/game-huds/style-competitive-arena.png)

- Best fit: Round-based or hero PvP with rapid information triage.
- Visual construction: Angular team plates, high contrast, consistent game-specific icons, compact score/time block and explicit selected states.
- Components: Round timer; team score; small map; loadout; cooldowns; health/shield.
- Verify: Keep a consistent combat layout. Separate spectator-only details from player information. Check crowded teamfights, death and round reset.

### Industrial / extraction survival

[![Original Industrial / extraction survival HUD mockup](../assets/game-huds/style-extraction-survival.png)](../assets/game-huds/style-extraction-survival.png)

- Best fit: Loot, injuries, equipment condition and uncertain retreat.
- Visual construction: Dark industrial surfaces, stencilled typography, durable condition pictograms and amber warning accents.
- Components: Extraction clock; compass; stamina, injury and carrying capacity; equipment hotbar; context pickup.
- Verify: Keep dangers discoverable without overflowing detail. Show capacity, item condition and extraction requirements before commitment; disclose what will be lost on extraction failure.

### Motorsport / telemetry

[![Original Motorsport / telemetry HUD mockup](../assets/game-huds/style-motorsport.png)](../assets/game-huds/style-motorsport.png)

- Best fit: Road, rally or circuit racing.
- Visual construction: Thin technical numeric typography, stacked gear indicator, curved rev meter, minimal opaque backplates and readable timing.
- Components: Speed; gear; RPM; lap; position; gap and route; optional damage/fuel.
- Verify: Update speed smoothly with real vehicle state. Emphasize direction and overspeed near decisions, not the entire telemetry feed. Verify cockpit, chase and ultrawide views.

### Aviation / cockpit instrument

[![Original Aviation / cockpit instrument HUD mockup](../assets/game-huds/style-aviation.png)](../assets/game-huds/style-aviation.png)

- Best fit: Flight or flight-inspired simulation.
- Visual construction: Clean phosphor-style marks, instrument grid, pitch lines and scale ticks with supported high-contrast variants.
- Components: Heading; pitch ladder; speed and altitude tapes; horizon; stall warning; throttle.
- Verify: Keep physical units and flight reference systems explicit. Test invalid/no sensor states, camera field of view and real-world-looking controls against current simulation state.

### Sci-fi / holographic helmet

[![Original Sci-fi / holographic helmet HUD mockup](../assets/game-huds/style-space-helmet.png)](../assets/game-huds/style-space-helmet.png)

- Best fit: Space exploration, mech or spaceship action.
- Visual construction: Cool emissive lines, radial sensor motifs, smoked dark panel material and distinct labels. Use glow sparingly.
- Components: Hull; oxygen; shields; heat; sensor lock; waypoint; throttle.
- Verify: Clamp gauge values correctly, test contrast with starfields and bright effects, offer fixed screen-space accessibility cues when visor motion or world effects hide readings.

### Fantasy / ornate action RPG

[![Original Fantasy / ornate action RPG HUD mockup](../assets/game-huds/style-fantasy-rpg.png)](../assets/game-huds/style-fantasy-rpg.png)

- Best fit: Fantasy action, spells and adventure.
- Visual construction: Gold filigree accents, weathered stone or leather framing, crafted resource shapes, generous central view and readable text.
- Components: Health/stamina/mana; selected action; status effects; boss health; quest cue.
- Verify: Show resource costs, status stacks and interruptions. Reserve ornamental frames for low-stakes areas and keep critical resource state clear.

### MMO / practical raid HUD

[![Original MMO / practical raid HUD HUD mockup](../assets/game-huds/style-mmo-raid.png)](../assets/game-huds/style-mmo-raid.png)

- Best fit: Party or raid cooperation with many simultaneous actions.
- Visual construction: Modular frames, repeatable icon grid, stable health colors and pinned core information. Support customizable layouts and opacity.
- Components: Party frames; role; health; debuffs; castbar; action bars; target health; objective.
- Verify: Make statuses distinguishable by icon, label and time. Filter irrelevant alerts, provide compact and high-readability configurations, and test at the maximum intended party size.

### Cozy / soft 3D casual

[![Original Cozy / soft 3D casual HUD mockup](../assets/game-huds/style-cozy-clay.png)](../assets/game-huds/style-cozy-clay.png)

- Best fit: Farming, decorating, adventure or crafting.
- Visual construction: Warm cream colors, rounded pill and capsule surfaces, illustrated tactile icons, gentle shadow and soft type.
- Components: Time/day; currency; task hint; selected tool; inventory shortcut; contextual interaction.
- Verify: Animate real milestones gently; prevent celebration spam. Keep actions distinct from labels, legible at small screens and accessible without constant animation.

### Colorful / mobile action

[![Original Colorful / mobile action HUD mockup](../assets/game-huds/style-mobile-action.png)](../assets/game-huds/style-mobile-action.png)

- Best fit: Mobile action with movement and multiple simultaneous inputs.
- Visual construction: Large thumb-friendly round controls, colorful original icons, simple reward cues and unobtrusive edge panels.
- Components: Virtual joystick; primary action; ability buttons; health; currency; mini-map.
- Verify: Place actions by reach and gameplay cadence, allow adjustable size/placement where feasible, and ensure notches/system gestures and simultaneous movements do not block controls.

### Retro / pixel platformer

[![Original Retro / pixel platformer HUD mockup](../assets/game-huds/style-pixel-adventure.png)](../assets/game-huds/style-pixel-adventure.png)

- Best fit: Pixel adventure, side-scroller or arcade progression.
- Visual construction: Crisp pixel boundaries, limited colors, blocky icons, prominent digits and minimal rectangular panels.
- Components: Hearts/lives; collectible count; score; stage; jump/interaction prompt.
- Verify: Use nearest-neighbor sampling where appropriate, preserve pixel grid alignment and include a scalable readable text option; verify multiple viewport ratios.

### Strategy / command console

[![Original Strategy / command console HUD mockup](../assets/game-huds/style-strategy-rts.png)](../assets/game-huds/style-strategy-rts.png)

- Best fit: RTS, tactics, settlement simulation or tactical management.
- Visual construction: Compact structured information, group controls and strong separation between view, unit status and commands.
- Components: Resources; minimap; selection card; unit stats; build queue; command palette.
- Verify: Group controls by purpose; display reason for disabled orders; show selected vs unselected units without color-only differentiation. Keep UI navigation and map alternatives accessible.

### Immersive / restrained survival horror

[![Original Immersive / restrained survival horror HUD mockup](../assets/game-huds/style-immersive-horror.png)](../assets/game-huds/style-immersive-horror.png)

- Best fit: Suspenseful exploration with sparse screen overlays.
- Visual construction: Low-saturation materials, subtle darkness, diegetic device metaphor and one high-contrast safety cue.
- Components: Flashlight battery; physical watch health; subtle interaction prompt; optional subtitles with directional cues.
- Verify: Provide optional persistent accessible readouts for critical info. Avoid unavoidable strobing, motion distortion, ambiguous resource changes or unreadable low-light cues.

### Rhythm / neon arcade

[![Original Rhythm / neon arcade HUD mockup](../assets/game-huds/style-rhythm-arcade.png)](../assets/game-huds/style-rhythm-arcade.png)

- Best fit: Timing challenges and musical patterns.
- Visual construction: Clear lane geometry, high-contrast target zones, one accent per lane, rhythmic feedback without overbearing glow.
- Components: Timing lanes; judgment; combo; multiplier; score; progress line.
- Verify: Calibrate audiovisual/input latency; communicate timing offsets and misses. Offer reduced effects, distinguish lanes by shape/position and keep score separate from the input zone.

### Sports / broadcast editorial

[![Original Sports / broadcast editorial HUD mockup](../assets/game-huds/style-sports-broadcast.png)](../assets/game-huds/style-sports-broadcast.png)

- Best fit: Team sports with score, clock and state transitions.
- Visual construction: Broadcast-inspired compact panels, stable numbers, explicit team names and restrained segment graphics.
- Components: Scoreboard; match clock; possession; selected athlete; stamina; radar; contextual rules.
- Verify: Reflect substitutions, overtime, stoppage and possession correctly; clearly distinguish camera broadcast overlays from controllable player cues.

## Illustrated glossary of 48 HUD terms

Every term in this reference has its own visual. Match common player requests to the right term and use the explanatory implementation guidance and checks. Open the image for full size.

### Presentation and visual language

| Illustration | Term and user language | Build and verify |
|---|---|---|
| [![Screen-space HUD illustration](../assets/game-huds/term-screen-space-hud.png)](../assets/game-huds/term-screen-space-hud.png) | **Screen-space HUD**<br>“Always show this at the screen edge.” | A display fixed to the viewport, independent of the camera or world objects. Anchor health and ammo to the safe viewport; update from gameplay state.<br>**Verify:** Check different screen sizes and camera modes. |
| [![Diegetic UI illustration](../assets/game-huds/term-diegetic-ui.png)](../assets/game-huds/term-diegetic-ui.png) | **Diegetic UI**<br>“Put the health or fuel on the character’s equipment.” | Information visible through an object that belongs in the fictional world, such as a vehicle dashboard. Design its physical display and offer an accessible fallback if it can be obscured.<br>**Verify:** Check camera angle, lighting, occlusion and viewing distance. |
| [![Spatial marker illustration](../assets/game-huds/term-spatial-marker.png)](../assets/game-huds/term-spatial-marker.png) | **Spatial marker**<br>“Put a marker above the target or in the 3D world.” | A location-linked indicator the player sees even if it is not part of the fiction. Project world coordinates to the view and define distance and off-screen behavior.<br>**Verify:** Check behind-camera, occluded and off-screen targets. |
| [![Meta feedback illustration](../assets/game-huds/term-meta-feedback.png)](../assets/game-huds/term-meta-feedback.png) | **Meta feedback**<br>“Make the screen respond when I get hit or hurt.” | A visual representation of a fictional state outside the physical world. A restrained edge tint or clearly labelled directional cue can communicate injury.<br>**Verify:** Keep damage readable without disruptive flashing; supply optional alternative signals. |
| [![Contextual HUD illustration](../assets/game-huds/term-contextual-hud.png)](../assets/game-huds/term-contextual-hud.png) | **Contextual HUD**<br>“Hide clutter until I need it.” | Show relevant information on state transitions: nearby interactables, an active objective, or recovery. Define when each component appears, persists and disappears.<br>**Verify:** Ensure urgent warnings and optional persistent cues remain available. |
| [![Backplate / scrim illustration](../assets/game-huds/term-backplate-scrim.png)](../assets/game-huds/term-backplate-scrim.png) | **Backplate / scrim**<br>“Text disappears against the sky.” | A local opaque backing or graded overlay establishes contrast independent of scene composition. Choose backing opacity that supports legibility.<br>**Verify:** Measure against bright, dark and noisy gameplay. |
| [![Typographic hierarchy illustration](../assets/game-huds/term-typographic-hierarchy.png)](../assets/game-huds/term-typographic-hierarchy.png) | **Typographic hierarchy**<br>“Make the important number pop.” | Use type weight, scale, color role and spacing to communicate importance. Reserve high emphasis for a primary metric and keep labels readable.<br>**Verify:** Test labels and numbers at distance and at large text settings. |
| [![Semantic color illustration](../assets/game-huds/term-semantic-color.png)](../assets/game-huds/term-semantic-color.png) | **Semantic color**<br>“Keep damage and healing clear with style.” | Give colors stable functional meanings and pair them with shapes or labels. A shield icon and plus icon retain meaning without color.<br>**Verify:** Test color-vision settings and grayscale. |

### Resources, status and progression

| Illustration | Term and user language | Build and verify |
|---|---|---|
| [![Health meter illustration](../assets/game-huds/term-health-meter.png)](../assets/game-huds/term-health-meter.png) | **Health meter**<br>“Give me the red/green health bar.” | A bounded readout of current vitality against its maximum. It can include numeric values, damage/heal transitions and critical thresholds.<br>**Verify:** Check damage, healing, zero, max changes, respawn and network correction. |
| [![Shield / armor layers illustration](../assets/game-huds/term-shield-armor.png)](../assets/game-huds/term-shield-armor.png) | **Shield / armor layers**<br>“I want armor on top of health.” | A separate protective pool or damage modifier, represented by clearly separated layers. Shield depletion should match the authored combat rules.<br>**Verify:** Check armor without shield, shield break, recharge and different max values. |
| [![Stamina meter illustration](../assets/game-huds/term-stamina-meter.png)](../assets/game-huds/term-stamina-meter.png) | **Stamina meter**<br>“Show how much sprint or dodge energy is left.” | A bounded energy meter tied to real spend/recover rules; display when the player needs to judge exertion.<br>**Verify:** Check exhaustion, recovery delay, action rejection and gameplay paused. |
| [![Ammo counter illustration](../assets/game-huds/term-ammo-counter.png)](../assets/game-huds/term-ammo-counter.png) | **Ammo counter**<br>“Show bullets left and spare bullets.” | Represent current magazine or chamber and reserve ammunition with distinct labels or grouping. Update when firing, reloading or switching weapon.<br>**Verify:** Test empty, reload cancellation, reserve shortage and non-ammo weapons. |
| [![Cooldown mask illustration](../assets/game-huds/term-cooldown-mask.png)](../assets/game-huds/term-cooldown-mask.png) | **Cooldown mask**<br>“Shade the ability until I can use it again.” | A timed radial wipe or filled overlay with a remaining time or ready cue. Drive it from authoritative ability readiness; distinguish cooldown from insufficient energy.<br>**Verify:** Check time zero, pause, duration changes and re-connected players. |
| [![Buff / debuff indicator illustration](../assets/game-huds/term-buff-debuff.png)](../assets/game-huds/term-buff-debuff.png) | **Buff / debuff indicator**<br>“Show when a power-up or poison wears off.” | A temporary beneficial or harmful gameplay status represented by icon, label, duration and optional stack count. Prioritize urgent changes and explain unfamiliar status symbols.<br>**Verify:** Check duplicate effects, expiry, dispel and stacking rules. |
| [![Resource counter illustration](../assets/game-huds/term-resource-counter.png)](../assets/game-huds/term-resource-counter.png) | **Resource counter**<br>“Show my coins or crafting materials.” | A unit-labelled readout of an actual inventory/economy quantity. Stable alignment prevents digits shifting other elements.<br>**Verify:** Check spend, gain, full inventory, large values and no fabricated transactions. |
| [![Progress meter illustration](../assets/game-huds/term-progress-meter.png)](../assets/game-huds/term-progress-meter.png) | **Progress meter**<br>“Show how close I am to the next level.” | Visualize measurable progress from completed work to required work, paired with current/target and a label. For indefinite activity use a distinct waiting state.<br>**Verify:** Check completion, reset, quest replacement and variable targets. |

### Navigation, targeting and interaction

| Illustration | Term and user language | Build and verify |
|---|---|---|
| [![Minimap illustration](../assets/game-huds/term-minimap.png)](../assets/game-huds/term-minimap.png) | **Minimap**<br>“Give me a little map in the corner.” | A compact local map with orientation, player and relevant markers. Choose north-up or rotating explicitly and preserve readable scale.<br>**Verify:** Check hidden areas, zoom, player rotation, icon overlap and alternatives to map reading. |
| [![Compass strip illustration](../assets/game-huds/term-compass-strip.png)](../assets/game-huds/term-compass-strip.png) | **Compass strip**<br>“Show directions across the top.” | An angular heading strip with cardinal directions and landmark ticks. Wrap consistently at north and label the marker relationship.<br>**Verify:** Check rotation, wrap-around and camera vs movement heading. |
| [![Waypoint illustration](../assets/game-huds/term-waypoint.png)](../assets/game-huds/term-waypoint.png) | **Waypoint**<br>“Show me how far the mission is.” | A cue connected to the active destination, often with distance or objective name. Correctly handle route and world position.<br>**Verify:** Check marker occlusion, arrival, units and a removed destination. |
| [![Objective tracker illustration](../assets/game-huds/term-objective-tracker.png)](../assets/game-huds/term-objective-tracker.png) | **Objective tracker**<br>“Keep the next mission step visible.” | A concise list of the current meaningful objective and progress. Change it with quest state rather than leaving irrelevant goals on screen.<br>**Verify:** Check trackers after completion, cancellation, optional objectives and lengthy localization. |
| [![Off-screen indicator illustration](../assets/game-huds/term-offscreen-indicator.png)](../assets/game-huds/term-offscreen-indicator.png) | **Off-screen indicator**<br>“Point to teammates or danger outside the camera.” | An edge indicator derived from the relative direction of a target that is outside the viewport. Clamp within safe bounds and convey whether it is threat, friend or goal.<br>**Verify:** Check movement across the edge, direction reversal and target deletion. |
| [![Reticle / crosshair illustration](../assets/game-huds/term-reticle.png)](../assets/game-huds/term-reticle.png) | **Reticle / crosshair**<br>“Give me a good aiming dot.” | A central or aim-dependent symbol conveying aim point or spread. Size/shape/color should be adaptable when useful.<br>**Verify:** Check camera FOV, scope transitions, bright backgrounds and actual aim point. |
| [![Target lock illustration](../assets/game-huds/term-target-lock.png)](../assets/game-huds/term-target-lock.png) | **Target lock**<br>“Show which enemy is selected.” | Outline or bracket the selected target and communicate target name or action context when appropriate. Keep this tied to actual target selection.<br>**Verify:** Check multiple targets, deselection, out-of-range and failed target acquisition. |
| [![Interaction prompt illustration](../assets/game-huds/term-interaction-prompt.png)](../assets/game-huds/term-interaction-prompt.png) | **Interaction prompt**<br>“Tell me what key to use near a door.” | A context-specific control glyph and action label. Map to the active input scheme; make press vs hold explicit.<br>**Verify:** Check unavailable actions, remapping, input changes and interaction distance. |

### Actions and feedback

| Illustration | Term and user language | Build and verify |
|---|---|---|
| [![Hotbar illustration](../assets/game-huds/term-hotbar.png)](../assets/game-huds/term-hotbar.png) | **Hotbar**<br>“Give me slots for quick tools or spells.” | An ordered set of quickly accessible actions or items, with explicit assigned shortcut, selection and unavailable states.<br>**Verify:** Check empty slots, changing assignment, selection after respawn and controller navigation. |
| [![Radial menu illustration](../assets/game-huds/term-radial-menu.png)](../assets/game-huds/term-radial-menu.png) | **Radial menu**<br>“I want a weapon wheel.” | An action palette organized in sectors around an origin. Show selected segment, available choices and an alternate navigation method when feasible.<br>**Verify:** Check stick dead zone, keyboard/touch alternatives, cancellation and repeated opening. |
| [![Cast bar illustration](../assets/game-huds/term-cast-bar.png)](../assets/game-huds/term-cast-bar.png) | **Cast bar**<br>“Show how long the spell takes to use.” | A determinate timer for an ongoing action, distinct from a cooldown. Communicate interruption and completion, using the actual game rules.<br>**Verify:** Check cancellation, moving, stun, latency and immediate spells. |
| [![Hold progress illustration](../assets/game-huds/term-hold-progress.png)](../assets/game-huds/term-hold-progress.png) | **Hold progress**<br>“Hold the button to interact.” | A temporary progress signal for a continuous input action, paired with the action label and a remappable alternative where practical.<br>**Verify:** Check release reset, interrupted action, success and input accessibility. |
| [![Toast notification illustration](../assets/game-huds/term-toast.png)](../assets/game-huds/term-toast.png) | **Toast notification**<br>“Pop up a quick notice when I collect something.” | A temporary message confirming a meaningful state change without taking focus away from gameplay. Coalesce repeated events and retain important info elsewhere.<br>**Verify:** Check message stacking, duration, notification storm and dismissal. |
| [![Damage direction indicator illustration](../assets/game-huds/term-damage-direction.png)](../assets/game-huds/term-damage-direction.png) | **Damage direction indicator**<br>“Tell me which side I was hit from.” | A directional signal aligned to attacker or impact direction, paired with a meaningful cue. Render from actual game events and provide accessible sensory alternatives.<br>**Verify:** Check camera turn, rear impact, overlapping impacts and reduced effects. |
| [![Floating damage number illustration](../assets/game-huds/term-damage-number.png)](../assets/game-huds/term-damage-number.png) | **Floating damage number**<br>“Show hits or crits above enemies.” | A short spatial number representing applied damage or healing, with a different shape/label for critical results. Use the actual accepted damage value.<br>**Verify:** Check pooling, motion reduction, dense combat and object destruction. |
| [![Control state indicator illustration](../assets/game-huds/term-state-indicator.png)](../assets/game-huds/term-state-indicator.png) | **Control state indicator**<br>“Make it clear when a button is disabled or selected.” | Use distinct appearances and meaningful messages for idle, focus, selected, active, cooldown and unavailable states. Preserve non-color cues.<br>**Verify:** Check all supported input methods, accidental activation and selection after disabled. |

### Layout, controls and responsive sizing

| Illustration | Term and user language | Build and verify |
|---|---|---|
| [![Safe zone / safe area illustration](../assets/game-huds/term-view-safe-zone.png)](../assets/game-huds/term-view-safe-zone.png) | **Safe zone / safe area**<br>“Keep UI away from notches, TV edges and corners.” | An inset usable rectangle accounting for platform display and system overlays. Position critical UI relative to safe bounds.<br>**Verify:** Check consoles, phones, rotations and user-adjustable safe zones. |
| [![Anchors illustration](../assets/game-huds/term-anchors.png)](../assets/game-huds/term-anchors.png) | **Anchors**<br>“Keep health on the left when the screen changes.” | Reference points or edges used to position a component as its parent changes dimensions. Use alignment and offsets intentionally.<br>**Verify:** Check 4:3, 16:9, ultrawide and mobile layouts. |
| [![DPI / UI scaling illustration](../assets/game-huds/term-dpi-scaling.png)](../assets/game-huds/term-dpi-scaling.png) | **DPI / UI scaling**<br>“Let people make everything larger without overlap.” | Scale presentation in relation to device resolution, intended physical size and player preference. Let containers resize and reflow.<br>**Verify:** Check scale extremes, text wrapping, focus and available gameplay area. |
| [![Nine-slice / 9-patch illustration](../assets/game-huds/term-nine-slice.png)](../assets/game-huds/term-nine-slice.png) | **Nine-slice / 9-patch**<br>“Stretch a fancy frame without wrecking corners.” | Split a border texture into fixed corners, stretchable edges and a fillable center. Choose margins that preserve the authored detail.<br>**Verify:** Check smallest/largest panel states, aspect and texture sampling. |
| [![Z-order / layering illustration](../assets/game-huds/term-z-order.png)](../assets/game-huds/term-z-order.png) | **Z-order / layering**<br>“Keep tooltips above windows and things behind the HUD.” | A controlled visual stacking order, with world scene, HUD, modal and urgent labels ordered by purpose. Align input capture with the visible modal.<br>**Verify:** Check focus and clicks when multiple overlays open. |
| [![Focus ring / focus graph illustration](../assets/game-huds/term-focus-ring.png)](../assets/game-huds/term-focus-ring.png) | **Focus ring / focus graph**<br>“Make controller buttons highlight properly.” | An explicit visible focused control and logical keyboard/gamepad movement between controls. Preserve and restore focus around overlays.<br>**Verify:** Check every screen with keyboard/controller, back action and disabled items. |
| [![Touch target illustration](../assets/game-huds/term-touch-target.png)](../assets/game-huds/term-touch-target.png) | **Touch target**<br>“Make phone buttons bigger and easier to hit.” | An interactive hit region sized and separated for useful physical touch, often larger than its icon. Avoid conflicts with neighboring actions.<br>**Verify:** Test device reach, simultaneous touch and system gestures. |
| [![Adaptive HUD layout illustration](../assets/game-huds/term-responsive-layout.png)](../assets/game-huds/term-responsive-layout.png) | **Adaptive HUD layout**<br>“Make the HUD actually fit different screens.” | Rearrange or reflow components by aspect ratio, input type and available safe space while preserving required information.<br>**Verify:** Test narrow, wide, ultra-wide, high UI scale and split-screen if supported. |

### Accessibility, data and performance

| Illustration | Term and user language | Build and verify |
|---|---|---|
| [![Contrast illustration](../assets/game-huds/term-contrast.png)](../assets/game-huds/term-contrast.png) | **Contrast**<br>“I can’t read the HUD when the background changes.” | Luminance separation between meaningful foreground and its actual composed background. Apply readable type, outline/backing and adjustable settings.<br>**Verify:** Measure representative gameplay states using platform guidance. |
| [![Subtitles / captions illustration](../assets/game-huds/term-subtitles-captions.png)](../assets/game-huds/term-subtitles-captions.png) | **Subtitles / captions**<br>“Show dialogue and important sounds.” | Subtitles convey spoken dialogue; captions include important non-speech sound information. Offer readable backgrounds, speaker info and appropriate directional info.<br>**Verify:** Check overlap, reading time, actual sounds, speaker attribution and font/size options. |
| [![Multimodal feedback illustration](../assets/game-huds/term-multimodal-feedback.png)](../assets/game-huds/term-multimodal-feedback.png) | **Multimodal feedback**<br>“Make the hit feel clear even if I miss one cue.” | Pair meaningful visual information with audio and/or haptics, and include a useful visual/text or equivalent alternative when sound is critical.<br>**Verify:** Test muted audio, disabled vibration, reduced effects and color-vision settings. |
| [![Reduced motion / effects illustration](../assets/game-huds/term-reduced-motion.png)](../assets/game-huds/term-reduced-motion.png) | **Reduced motion / effects**<br>“Make it less flashy and easier on my eyes.” | Offer alternatives to nonessential movement, heavy blur, screen shake or flashes while preserving gameplay information and response.<br>**Verify:** Test frequent effects, repeated failure, motion off and default readability. |
| [![Event-driven updates illustration](../assets/game-huds/term-event-driven-updates.png)](../assets/game-huds/term-event-driven-updates.png) | **Event-driven updates**<br>“Update the HUD when something changes.” | Subscribe UI components to real gameplay state changes rather than rebuilding the entire display on every frame. Initialize, update, and unsubscribe cleanly.<br>**Verify:** Compare profiler results; ensure initial and reconnected states match authoritative data. |
| [![Widget invalidation / caching illustration](../assets/game-huds/term-widget-invalidation.png)](../assets/game-huds/term-widget-invalidation.png) | **Widget invalidation / caching**<br>“Make the fancy HUD lighter on performance.” | Cache stable layout or rendering work and refresh when relevant properties change. Profile caches, animation and memory costs in the actual engine.<br>**Verify:** Stress-test rapidly changing values and stale cached visual states. |
| [![Input glyph / input mode illustration](../assets/game-huds/term-input-glyph.png)](../assets/game-huds/term-input-glyph.png) | **Input glyph / input mode**<br>“Use E on keyboard and A on controller automatically.” | Display the current action binding using the supported input scheme, not a hardcoded keyboard prompt. Update when bindings or device modes change.<br>**Verify:** Check remap, gamepad model, keyboard/gamepad switch and touch. |
| [![Localization / text expansion illustration](../assets/game-huds/term-localization.png)](../assets/game-huds/term-localization.png) | **Localization / text expansion**<br>“Make long translated words fit.” | Allow room for translated labels, formatting, script direction and font glyphs, rather than baking critical text into art. Use localized strings and real units.<br>**Verify:** Check long strings, missing glyphs, text direction, numbers, and reading order. |

## Professional implementation workflow

Define a state contract for every component before wiring it to the UI. Include the authoritative source, units, initial value, events, valid ranges, presentation states, update timing, when it hides, whether it can be configured, and the failure/reconnect behavior. Resource display, selected item, round timers and quest state must reflect the actual simulation. During networking, messages update local presentation from the authoritative game model; the UI must not independently grant loot, change damage, or invent purchase success. Let current values override delayed animation. Show pending/confirmed/failed states where the gameplay itself is asynchronous.

Example health component contract:

| Decision | Specification example |
|---|---|
| Gameplay source | Current health and max health from the project's player health state |
| Initial presentation | On create, read one valid snapshot, then subscribe to changes |
| State changes | Receive health/max changes, normalize safely, update text and meter; animate decorative trailing feedback only if it cannot mislead |
| Invalid / unresolved state | Show a neutral waiting state while loading; do not make up health or silently display zero as if dead |
| Accessibility | Numeric value, optional size/backing, clear critical-health cue with alternate signal |
| Lifecycle | Unsubscribe on teardown, reinitialize on respawn or possession changes, verify pause/reconnect |

Use the existing project architecture. For Unreal Engine, use UMG `UserWidget` compositions, `ProgressBar`, named slots and anchor/safe-zone widgets, or CommonUI/input support where justified. UMG's raw bound attributes can poll each frame. Prefer gameplay events or suitable view models and profile invalidation/Retainer Panel only where measurements indicate a benefit. Use Widget Components for world UI. Consult the current Unreal project version and official docs: [UMG best practices](https://dev.epicgames.com/documentation/unreal-engine/umg-best-practices-in-unreal-engine), [UMG performance](https://dev.epicgames.com/documentation/unreal-engine/optimization-guidelines-for-umg-in-unreal-engine), [UMG safe zones](https://dev.epicgames.com/documentation/unreal-engine/umg-safe-zones-in-unreal-engine), [Widget Components](https://dev.epicgames.com/documentation/unreal-engine/widget-components-in-unreal-engine), [Common UI](https://dev.epicgames.com/documentation/unreal-engine/common-ui-plugin-for-advanced-user-interfaces-in-unreal-engine). Other engines: [Roblox UI](https://create.roblox.com/docs/ui), [Roblox HUD meters](https://create.roblox.com/docs/tutorials/use-case-tutorials/ui/create-hud-meters), [Unity Canvas UI](https://docs.unity3d.com/Manual/UISystem.html), [Godot GUI](https://docs.godotengine.org/en/stable/tutorials/ui/index.html).

Before building a whole UI, make a concise visual specification for the current genre. Name style and UI mode, device and controls, font roles, color tokens, component rules, real state sources, UI interaction states, motion, and the locations of critical cues. Create original art/icons from the project direction or use assets with appropriate rights. Ask for approval of a visual direction when wrong choice is expensive; implement a small reversible slice if the user delegated creative decisions.

## Playtest and accessibility checklist

Use actual gameplay conditions and relevant settings. Xbox Accessibility Guidelines provide practical game-specific targets and examples. XAG 102 recommends at least 4.5:1 for standard-scale important elements, and 3:1 for large-scale important elements, with separate platform-relative sizing definitions. Use its details to evaluate the composed HUD, including backgrounds in motion. [XAG 101 text display](https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-101-text-display), [XAG 102 contrast](https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-102-contrast)

- [ ] New player identifies the immediate objective, health or comparable state, and available actions without being coached.
- [ ] Important cues remain readable at high and low UI scale, at supported physical viewing distances, in bright/dark environments, and during effects-heavy scenes.
- [ ] Functional status uses supplementary shapes, labels, position or equivalent signals. Test in grayscale and suitable color vision representations. Audio-only information has useful alternatives where critical. [XAG 103 additional channels](https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-103-additional-cues)
- [ ] Input-dependent prompts match the current action binding. Menus are reachable, navigable and escapable with supported input modes, visible focus, and logical traversal. Touch controls remain reachable without blocking gameplay. [XAG 112 UI navigation](https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-112-ui-navigation)
- [ ] Captions communicate useful dialogue/sounds, do not overlap critical information, and have readable size and backgrounds. [XAG 104 subtitles and captions](https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-104-subtitles-captions)
- [ ] Reduced-effects settings preserve useful feedback. Verify screen shake, flashes, repeated transitions and options to disable nonessential movement or effects. [XAG 117 motion](https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-117-visual-distractions-motion), [XAG 118 photosensitivity](https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-118-photosensitivity)
- [ ] Test safe zones, UI scale, text expansion, supported aspect ratios, mobile orientations, controller prompts and split-screen if supported. Check long translated strings and scale rather than hiding essential text.
- [ ] Test actual low, max, empty, blocked, failed, loading, paused, dead, respawned, disconnected and reconnected states relevant to the specific component. No progress, purchase, or score can display as successful without the corresponding game result.
- [ ] Profile HUD update costs and screen-space/world-space rendering. Inspect performance with maximum visible units, particles, simultaneous alerts or effects. Test actual target hardware where available.
- [ ] Capture before/after gameplay, record what is implemented and tested, note remaining evidence such as device or playtest coverage, and do not infer user satisfaction from visual style alone.

Research references: [Xbox Accessibility Guidelines index](https://docs.xbox.com/build/game-principles/accessibility/xbox-accessibility-guidelines), [Game UI/UX practice from Riot Games' art education series](https://www.youtube.com/watch?v=sc3h5JXtIzw), [Epic mobile design guidance](https://dev.epicgames.com/documentation/fortnite/designing-for-mobile-in-fortnite). Adapt guidelines to the project's actual platform, design and performance targets.
