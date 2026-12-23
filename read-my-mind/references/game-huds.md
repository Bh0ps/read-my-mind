# Game HUD design and illustrated technical reference

For expensive nameplates, menus or delayed feedback see [game performance](game-performance.md). Profile outside the normal player view.

Open the [Game HUD Atlas](../assets/game-hud-atlas.html) for 16 full scenes and 48 illustrated terms. For a direct comparison, use [the design clinic](design-clinic.md) and its interactive watering example. Each picture is a fictional design study with example state. Use project data for implementation.

## Try the interface in context

Open a scene and choose **Open in-game UI**. Switch between Scene and the interactive layer. Try a control, then Reset. Use Zoom and pan on phones. The illustrated frames stay still. The arrows cycle through 16 studies.

For a finished game, capture the same camera in live play, with a menu open, after confirmation and after dismissal. Give the player a clear way back. Bind quantity, cost, cooldown and eligibility to authoritative state. Reject stale actions, restore focus and verify the outcome before showing success. Pause only when the game allows it. In multiplayer, keep urgent cues visible and offer quick bindings. Test with actual input devices and real gameplay pressure.

Before styling, name the player’s verb and sketch the interaction around it. Compare the silhouette with labels and colors hidden. If an unrelated game could take the same panel unchanged, redesign the control, its position and its timing. Keep familiar conventions when they aid play. A listening cue might need only a caption, a pass needs a target on the pitch, and a flight reference belongs beside its scale. Never add decoration or extra steps just to look different.

## Decide what belongs on screen before styling it

Start with the exact moment the player is struggling with. Observe the actual camera, surroundings, objective, input method, abilities and pressure. Protect the aiming line, the ball, the landing area or the subject of observation. The right answer may be a permanent instrument, a brief cue, an accessible alternative or a clear view.

| Player need | Where the information belongs | Examples |
|---|---|---|
| Affects a repeated, urgent decision | At a stable glance location or an existing readable instrument | Entry speed in a rally, health during a raid |
| Useful during an interaction | Next to that target, or in a stable prompt area if motion is distracting | Capacity before taking loot, watering progress during a hold |
| Needed for occasional review | An accessible journal, pause screen, inventory or optional view | Crafting recipes, full route history, advanced statistics |
| Helps a player perceive or operate the game | A configurable cue or equivalent channel that keeps working in quiet layouts | Directional captions, reticle assistance, held-action toggle, larger labels |
| Needed by developers to diagnose a build | A deliberate developer mode, excluded from ordinary player view | Raw velocity vectors, frame time, world coordinates, build identifiers |
| Has no gameplay, expressive or access purpose | Leave it out | A stamina bar for an observer who never tires |

**Require a specific reason for telemetry.** Which action changes if this number changes? What game state produces it, in which units and at what useful precision? Who needs it, when is it visible and what makes it disappear? “Make it stylish” cannot invent a mechanic. A user who asks for a speedrunning display, cockpit, diagnostics or rich instrumentation should get a purposeful one. Preserve requested style and player options.

Try covering a suspected distraction in an actual play frame. If play gets harder, restore the useful signal and improve its presentation. If the scene already communicates the state, consider a lighter cue or move it to the relevant interaction. Test with and without assistance. Use the [review guide](design-review.md) for common template habits and the [research notes](evidence-library.md) for the limits of the evidence.

Use [interface styles](ui-styles.md) for materials and interaction and [game art](art-styles.md) for the world. Match the brief, engine and assets. Choose the few details that matter. Build one representative moment, wire it to real state and check the next transition before rolling out a pattern.

## Choose the presentation approach

HUD is short for heads-up display: information the player accesses during active gameplay without opening a separate full-screen menu. Presentation approaches can be combined within a game.

- **Screen-space overlay:** interface attached to the viewport, commonly scores, health, ammo and interaction controls.
- **Diegetic display:** an interface visible within the game fiction, such as a vehicle's instrument cluster or equipment's oxygen display.
- **Spatial display:** information at a world location, even when it is a player-facing overlay such as a marker over an NPC.
- **Meta representation:** a game-state visualization outside the physical fictional environment, such as a screen-edge injury cue.

Use the pictures for these four terms below and choose by task utility, not immersion as an abstract target. Fagerholt and Lorentzon's thesis describes these presentation categories. A 2018 comparative FPS study found different benefits for different information types, including better performance with an overlay for health and with spatial/diegetic displays for ammunition in its tests; this suggests evaluating each cue for actual decisions rather than copying one approach everywhere. [Fagerholt and Lorentzon, Beyond the HUD](https://publications.lib.chalmers.se/records/fulltext/111921.pdf), [Comparative game HUD study, 2018](https://www.csit.carleton.ca/~rteather/pdfs/Entertainment-Computing-HUDS.pdf)

## Sixteen visual directions

Choose by the player's question. These directions can share a mechanic without sharing ornament or layout. Each image opens at full size.

### Cozy gardening

**Can I stop watering this bed?**

[![A clay gardener waters seedlings. A cream label and a blue fill mark the active bed beside the spout.](../assets/game-huds/style-cozy-clay.jpg)](../assets/game-huds/style-cozy-clay.jpg)

- **Design.** Soft clay forms, warm paper, outlined droplet, short fill.
- **Use.** Show a brief label only if watering takes time. Use the selected bed’s confirmed progress and place it beside the action. Leave the spout and soil visible.
- **State.** Clear on completion, release, loss of focus or switching beds. A tap-only game may need only darkened soil and a completion cue.
- **Check.** Cancel at halfway, change beds and return. Confirm each value belongs to the right bed. Check a hold alternative.

### Rally driving

**How hard should I brake before the left?**

[![A rally car approaches a left bend. A left 3 pace note shows 60 m. The dial reads 86 km/h in third gear.](../assets/game-huds/style-motorsport.jpg)](../assets/game-huds/style-motorsport.jpg)

- **Design.** Angled pace note, high-contrast numeral, short rev arc.
- **Use.** Show readable vehicle speed and engaged gear away from the turn. Use a distance and bend note only when the game supplies pace notes. The 3 in the arrow is this game’s corner grade.
- **State.** Advance notes as the route changes. Recompute units on preference changes. Keep raw vectors and coordinates in tools.
- **Check.** Compare stationary, braking, reverse and restart. Verify the unit conversion and that the route stays visible. Never treat this game example as road advice.

### Quiet observation

**Can I identify the bird from its outline?**

[![An egret stands against pink water, cliffs and a distant lighthouse. Its outline and reflection are uninterrupted.](../assets/game-huds/style-field-observation.jpg)](../assets/game-huds/style-field-observation.jpg)

- **Design.** Watercolor silhouettes, atmospheric depth, no permanent layer.
- **Use.** Leave the view clear between actions. A visible subject and a learnable interaction may already convey everything. Offer a field guide, captions, audio description or optional highlighting where appropriate.
- **State.** Open guidance on demand and return to the same view. Keep player-selected access settings active and preserve an obvious way to recall help.
- **Check.** Have a new player open and dismiss the guide, identify the bird and repeat with assistance. Check the return path without relying on sound.

### Tactical shooter

**Can I cross the archway or should I reload?**

[![A small crosshair sits in an archway. Health reads 84 and the weapon has seven rounds loaded with 28 in reserve.](../assets/game-huds/style-tactical-shooter.jpg)](../assets/game-huds/style-tactical-shooter.jpg)

- **Design.** Short stroked reticle, aligned digits, distinct current and reserve.
- **Use.** Keep aim clear. Separate the weapon’s loaded count from reserve, with a second channel for health if damage exists. Follow the actual firing mode.
- **State.** Refresh on reload, swap, damage and possession change. Remove the reticle when another sight owns the aim point unless an access preference needs it.
- **Check.** Interrupt a reload and swap weapons. Check legibility against sun and shadow, reticle scale and a low-ammo signal that works without color.

### Competitive arena

**Can I commit a dash before the round ends?**

[![A skater approaches a glowing ball. The score is 2–1 with 48 seconds remaining. Two of three dash charges are ready.](../assets/game-huds/style-competitive-arena.jpg)](../assets/game-huds/style-competitive-arena.jpg)

- **Design.** Cel-shaded edges, skewed scoreboard, three discrete charges.
- **Use.** Keep score and round time together above the action. Draw one discrete slot per dash charge. Preserve the ball’s path.
- **State.** Spend and refill from the ability state. Freeze or resolve the clock from match rules. Reset both on a new round.
- **Check.** Spend the last charge, test overtime and spectating, then restart. Confirm teams remain distinguishable without color.

### Extraction survival

**Will the coil leave room for anything else?**

[![At a shipyard chest, a prompt previews a copper coil using the final pack slot. E takes it.](../assets/game-huds/style-extraction-survival.jpg)](../assets/game-huds/style-extraction-survival.jpg)

- **Design.** Weathered scene, crisp stencil type, one warm focus line.
- **Use.** Inspect the focused item and preview capacity after pickup. Put the consequence and bound action together. Use a leader only while the chest is in reach.
- **State.** Clear on loss of focus. Reflect success only after the inventory confirms. Handle a full pack, disconnect or another player getting there first.
- **Check.** Try the last free slot twice and leave range during a pending pickup. Check that the item is never duplicated.

### Flight simulator

**How is my simulated approach changing?**

[![The runway is unobstructed between two vertical scales. Indicated airspeed reads 76 knots and height above ground reads 420 feet.](../assets/game-huds/style-aviation.jpg)](../assets/game-huds/style-aviation.jpg)

- **Design.** Thin reference marks, labeled scales, fixed reading windows.
- **Use.** Use separate scales for indicated airspeed (IAS) and height above ground level (AGL). Mark knots (KT) and feet (FT) clearly. Keep the simulated runway visible.
- **State.** Use the correct simulator instruments. Distinguish invalid data from zero. Follow view changes, pauses and instrument settings.
- **Check.** Check units, climb and descent, missing data and cockpit visibility. This is a fictional game layout, unsuitable for flight instruction.

### Exploration helmet

**Where can I get air before it runs out?**

[![A visor frames a ringed planet. Oxygen is low at 18%. A line leads to the airlock 42 m away.](../assets/game-huds/style-space-helmet.jpg)](../assets/game-huds/style-space-helmet.jpg)

- **Design.** Curved framing, segmented gauge, projected location cue.
- **Use.** Combine the suit’s remaining oxygen with one reachable destination. Use words and shape for urgency. Position the marker against the actual airlock.
- **State.** Update range with movement. Change or remove the marker if the route becomes invalid. Clear low-air feedback when pressure is restored.
- **Check.** Check a blocked route, a refill, obstructed targets and quiet play. Avoid world speed unless motion control or docking needs it.

### Ornate fantasy RPG

**What is the next story action?**

[![A robed traveler faces a stag under golden trees. A small crest introduces the instruction to approach it.](../assets/game-huds/style-fantasy-rpg.jpg)](../assets/game-huds/style-fantasy-rpg.jpg)

- **Design.** Gold line ornament, serif title, low edge shading.
- **Use.** Let architecture and light guide the eye. Use a short location and one verb when the objective changes. Keep the landmark uncovered.
- **State.** Fade once the player has time to read, respecting persistence preferences. Keep the objective retrievable in the journal and update it after arrival.
- **Check.** Test a late arrival, skipping a scene, backtracking and a long translation. Confirm the same instruction can be read again.

### Party raid

**Who needs protection before Sunfire lands?**

[![Four party members face a lion. Ena is at 46%. The cast display shows 1.8 seconds and the selected ally has two available skills.](../assets/game-huds/style-mmo-raid.jpg)](../assets/game-huds/style-mmo-raid.jpg)

- **Design.** Dark plates, party rows, cast bar, protected center.
- **Use.** Co-locate party health and names. Show cast timing and the selected target with valid abilities. Leave the ground hazard visible. Density serves simultaneous decisions here.
- **State.** Track roster, target, cast interruption, range and cooldowns. Discard effects for actors that have left.
- **Check.** Interrupt the cast, change target mid-action and replace a teammate. Test larger text and an alternate hazard cue.

### Colorful touch action

**Can I block while moving?**

[![A blue chameleon faces two rolling enemies. A movement pad is on the left. A larger shield button and smaller jump button sit on the right.](../assets/game-huds/style-mobile-action.jpg)](../assets/game-huds/style-mobile-action.jpg)

- **Design.** Raised rims, tactile depth, contrasting shield and arrow.
- **Use.** Give the most urgent action the easiest target. Pair names with shapes. Leave room for thumbs and the approaching threat. Derive controls from actual bindings.
- **State.** Reflect available, pressed and unavailable states. Release interrupted touches. Respect handedness, safe areas and device changes.
- **Check.** Try moving and blocking together on the smallest supported screen. Check cancellation, drag-off, handedness and controller input.

### Pixel platformer

**Can I risk missing the jump?**

[![A fox approaches a gap beneath a bright moon. Two full hearts and one empty heart signal remaining health.](../assets/game-huds/style-pixel-adventure.jpg)](../assets/game-huds/style-pixel-adventure.jpg)

- **Design.** Stepped outline, finite slots, unoccupied landing area.
- **Use.** Use a small count of discrete hearts only when health is discrete. Match the pixel grid and keep the path and reward trail unobscured.
- **State.** Change a whole heart on actual damage or healing. Refresh on checkpoint restore. Avoid an invented life count in a one-hit game.
- **Check.** Take a hit, heal and reload the checkpoint. Check full versus empty shapes with hue removed and at different integer scales.

### Town strategy

**Can I increase output without exceeding capacity?**

[![A selected mill has two of three workers and 18 sacks in store. One worker can be assigned.](../assets/game-huds/style-strategy-rts.jpg)](../assets/game-huds/style-strategy-rts.jpg)

- **Design.** Parchment inspector, selection marker, comparable numbers.
- **Use.** Tie the inspector to the selected mill. Show staffing, relevant supplies, the available worker and a meaningful command. Keep unrelated production chains out of the panel.
- **State.** Refresh on selection or resource change. Explain a disabled action. Clear when selection ends or the mill disappears.
- **Check.** Assign the last worker, try again and switch buildings. Verify pending, confirmed and rejected assignments and focus return.

### Restrained horror

**What can I do at this door?**

[![A flashlight catches a brass door handle in a flooded corridor. The only prompt is E to listen.](../assets/game-huds/style-immersive-horror.jpg)](../assets/game-huds/style-immersive-horror.jpg)

- **Design.** Low-key lighting, one localized prompt, visible focus.
- **Use.** Anchor the current binding to the handle in range. Keep the rest of the corridor visible. Preserve optional sound captions, direction and persistence settings.
- **State.** Hide on exit or a blocked interaction. On use, replace the prompt with meaningful audio and an equivalent caption if enabled.
- **Check.** Walk past and back, rebind the key and play with sound off. Check that the caption gives equivalent information without spoiling hidden events.

### Print-style rhythm

**When should I press the next key?**

[![Three lanes cross a shared line marked D, F and J. A red note reaches the line with an On beat judgment.](../assets/game-huds/style-rhythm-arcade.jpg)](../assets/game-huds/style-rhythm-arcade.jpg)

- **Design.** Screen-print texture, lane grid, contrasting strike line.
- **Use.** Anchor notes to the audio timeline and visible strike line. Use lane position, binding and timing as well as color. Keep the central beat path readable.
- **State.** Synchronize the judgment with confirmed input. Rebuild timing on pause, seek and device changes. Keep nonessential effects outside the lanes.
- **Check.** Test calibrated delay, missed notes and resume at different frame rates. Ensure a reduced-effects option preserves timing.

### Broadcast sport

**How much time is left and who am I controlling?**

[![A football player controls the ball at midfield. A marker identifies the controlled player. The clock reads 82:14 at 1–1.](../assets/game-huds/style-sports-broadcast.jpg)](../assets/game-huds/style-sports-broadcast.jpg)

- **Design.** Editorial strip, team abbreviations, outlined selector.
- **Use.** Group team abbreviations, score and match time into a compact score strip. Use a separate marker for the controlled player.
- **State.** Follow the official match clock, stoppages and score corrections. Move the marker on player change. Suppress it in spectator views if appropriate.
- **Check.** Switch sides and players. Test a reversed score, extra time, replay, caption clearance and similar team colors.

## Illustrated glossary of 48 HUD terms

Every term in this reference has its own visual. Match common player requests to the right term and use the explanatory implementation guidance and checks. Open the image for full size.

### Presentation and visual language

| Illustration | Term and user language | Build and verify |
|---|---|---|
| [![The mountain moves left as the camera turns, but the health bar stays in the same corner.](../assets/game-huds/term-screen-space-hud.png)](../assets/game-huds/term-screen-space-hud.png) | **Screen-space HUD**<br>“Always show this at the screen edge.” | A display fixed to the viewport, independent of the camera or world objects. Anchor needed readouts to the safe viewport and update them from gameplay state.<br>**Verify:** Check different screen sizes and camera modes. |
| [![A diver’s suit has a built-in oxygen gauge reading 72 percent.](../assets/game-huds/term-diegetic-ui.png)](../assets/game-huds/term-diegetic-ui.png) | **Diegetic UI**<br>“Put the health or fuel on the character’s equipment.” | Information visible through an object that belongs in the fictional world, such as a vehicle dashboard. Design its physical display and offer an accessible fallback if it can be obscured.<br>**Verify:** Check camera angle, lighting, occlusion and viewing distance. |
| [![The pin follows the summit as the camera turns.](../assets/game-huds/term-spatial-marker.png)](../assets/game-huds/term-spatial-marker.png) | **Spatial marker**<br>“Put a marker above the target or in the 3D world.” | A location-linked indicator the player sees even if it is not part of the fiction. Project world coordinates to the view and define distance and off-screen behavior.<br>**Verify:** Check behind-camera, occluded and off-screen targets. |
| [![After a hit from the right, a colored band and arrow appear on the right edge.](../assets/game-huds/term-meta-feedback.png)](../assets/game-huds/term-meta-feedback.png) | **Meta feedback**<br>“Make the screen respond when I get hit or hurt.” | A visual representation of a fictional state outside the physical world. A restrained edge tint or clearly labelled directional cue can communicate injury.<br>**Verify:** Keep damage readable without disruptive flashing; supply optional alternative signals. |
| [![A gate offers the Open action only within reach.](../assets/game-huds/term-contextual-hud.png)](../assets/game-huds/term-contextual-hud.png) | **Contextual HUD**<br>“Hide clutter until I need it.” | Show relevant information on state transitions: nearby interactables, an active objective, or recovery. Define when each component appears, persists and disappears.<br>**Verify:** Ensure urgent warnings and optional persistent cues remain available. |
| [![The same 48 of 90 readout gets lost against the sky until a dark backing is added.](../assets/game-huds/term-backplate-scrim.png)](../assets/game-huds/term-backplate-scrim.png) | **Backplate / scrim**<br>“Text disappears against the sky.” | A local opaque backing or graded overlay establishes contrast independent of scene composition. Choose backing opacity that supports legibility.<br>**Verify:** Measure against bright, dark and noisy gameplay. |
| [![Speed, at 86 km/h, is easier to glance at than gear 3 or lap 2 of 5.](../assets/game-huds/term-typographic-hierarchy.png)](../assets/game-huds/term-typographic-hierarchy.png) | **Typographic hierarchy**<br>“Make the important number pop.” | Use type weight, scale, color role and spacing to communicate importance. Reserve high emphasis for a primary metric and keep labels readable.<br>**Verify:** Test labels and numbers at distance and at large text settings. |
| [![A cross, shield and warning triangle distinguish health, protection and hazards without color.](../assets/game-huds/term-semantic-color.png)](../assets/game-huds/term-semantic-color.png) | **Semantic color**<br>“Keep damage and healing clear with style.” | Give colors stable functional meanings and pair them with shapes or labels. A shield icon and plus icon retain meaning without color.<br>**Verify:** Test color-vision settings and grayscale. |

### Resources, status and progression

| Illustration | Term and user language | Build and verify |
|---|---|---|
| [![A hit for 35 reduces health from 84 to 49 out of 100.](../assets/game-huds/term-health-meter.png)](../assets/game-huds/term-health-meter.png) | **Health meter**<br>“Give me the red/green health bar.” | A bounded readout of current vitality against its maximum. It can include numeric values, damage/heal transitions and critical thresholds.<br>**Verify:** Check damage, healing, zero, max changes, respawn and network correction. |
| [![A 30-point hit empties a 25-point shield and reduces health from 100 to 95.](../assets/game-huds/term-shield-armor.png)](../assets/game-huds/term-shield-armor.png) | **Shield / armor layers**<br>“I want armor on top of health.” | A separate protective pool or damage modifier, represented by clearly separated layers. Shield depletion should match the authored combat rules.<br>**Verify:** Check armor without shield, shield break, recharge and different max values. |
| [![Energy falls from 80 to 12, below the 25 needed to dodge, then recovers to 62.](../assets/game-huds/term-stamina-meter.png)](../assets/game-huds/term-stamina-meter.png) | **Stamina meter**<br>“Show how much sprint or dodge energy is left.” | A bounded energy meter tied to real spend/recover rules; display when the player needs to judge exertion.<br>**Verify:** Check exhaustion, recovery delay, action rejection and gameplay paused. |
| [![Reloading changes loaded and spare rounds from 7 and 28 to 12 and 23. Both total 35.](../assets/game-huds/term-ammo-counter.png)](../assets/game-huds/term-ammo-counter.png) | **Ammo counter**<br>“Show bullets left and spare bullets.” | Represent current magazine or chamber and reserve ammunition with distinct labels or grouping. Update when firing, reloading or switching weapon.<br>**Verify:** Test empty, reload cancellation, reserve shortage and non-ammo weapons. |
| [![A four-second recovery ring empties toward two seconds, then a tick marks readiness.](../assets/game-huds/term-cooldown-mask.png)](../assets/game-huds/term-cooldown-mask.png) | **Cooldown mask**<br>“Shade the ability until I can use it again.” | A timed radial wipe or filled overlay with a remaining time or ready cue. Drive it from authoritative ability readiness; distinguish cooldown from insufficient energy.<br>**Verify:** Check time zero, pause, duration changes and re-connected players. |
| [![Haste has 12 seconds left. Two stacks of poison expire in three seconds.](../assets/game-huds/term-buff-debuff.png)](../assets/game-huds/term-buff-debuff.png) | **Buff / debuff indicator**<br>“Show when a power-up or poison wears off.” | A temporary beneficial or harmful gameplay status represented by icon, label, duration and optional stack count. Prioritize urgent changes and explain unfamiliar status symbols.<br>**Verify:** Check duplicate effects, expiry, dispel and stacking rules. |
| [![Spending 12 crystals reduces the owned quantity from 108 to 96.](../assets/game-huds/term-resource-counter.png)](../assets/game-huds/term-resource-counter.png) | **Resource counter**<br>“Show my coins or crafting materials.” | A unit-labelled readout of an actual inventory/economy quantity. Stable alignment prevents digits shifting other elements.<br>**Verify:** Check spend, gain, full inventory, large values and no fabricated transactions. |
| [![Three filled segments out of five show how many planks are fitted to the pier.](../assets/game-huds/term-progress-meter.png)](../assets/game-huds/term-progress-meter.png) | **Progress meter**<br>“Show how close I am to the next level.” | Visualize measurable progress from completed work to required work, paired with current/target and a label. For indefinite activity use a distinct waiting state.<br>**Verify:** Check completion, reset, quest replacement and variable targets. |

### Navigation, targeting and interaction

| Illustration | Term and user language | Build and verify |
|---|---|---|
| [![A north-up map shows a route from the player’s arrow across a river to a flagged camp.](../assets/game-huds/term-minimap.png)](../assets/game-huds/term-minimap.png) | **Minimap**<br>“Give me a little map in the corner.” | A compact local map with orientation, player and relevant markers. Choose north-up or rotating explicitly and preserve readable scale.<br>**Verify:** Check hidden areas, zoom, player rotation, icon overlap and alternatives to map reading. |
| [![The strip wraps from 350 degrees through north at zero to 10 degrees.](../assets/game-huds/term-compass-strip.png)](../assets/game-huds/term-compass-strip.png) | **Compass strip**<br>“Show directions across the top.” | An angular heading strip with cardinal directions and landmark ticks. Wrap consistently at north and label the marker relationship.<br>**Verify:** Check rotation, wrap-around and camera vs movement heading. |
| [![A camp flag 86 metres away gives way to an arrival message.](../assets/game-huds/term-waypoint.png)](../assets/game-huds/term-waypoint.png) | **Waypoint**<br>“Show me how far the mission is.” | A cue connected to the active destination, often with distance or objective name. Correctly handle route and world position.<br>**Verify:** Check marker occlusion, arrival, units and a removed destination. |
| [![The wheel is fitted. The next step is to attach the two remaining sails.](../assets/game-huds/term-objective-tracker.png)](../assets/game-huds/term-objective-tracker.png) | **Objective tracker**<br>“Keep the next mission step visible.” | A concise list of the current meaningful objective and progress. Change it with quest state rather than leaving irrelevant goals on screen.<br>**Verify:** Check trackers after completion, cancellation, optional objectives and lengthy localization. |
| [![An arrow at the right edge points toward a teammate outside the camera.](../assets/game-huds/term-offscreen-indicator.png)](../assets/game-huds/term-offscreen-indicator.png) | **Off-screen indicator**<br>“Point to teammates or danger outside the camera.” | An edge indicator derived from the relative direction of a target that is outside the viewport. Clamp within safe bounds and convey whether it is threat, friend or goal.<br>**Verify:** Check movement across the edge, direction reversal and target deletion. |
| [![Crosshair gaps widen when sprinting. The central aim point stays fixed.](../assets/game-huds/term-reticle.png)](../assets/game-huds/term-reticle.png) | **Reticle / crosshair**<br>“Give me a good aiming dot.” | A central or aim-dependent symbol conveying aim point or spread. Size/shape/color should be adaptable when useful.<br>**Verify:** Check camera FOV, scope transitions, bright backgrounds and actual aim point. |
| [![Brackets move from the first target to the second when the player switches lock.](../assets/game-huds/term-target-lock.png)](../assets/game-huds/term-target-lock.png) | **Target lock**<br>“Show which enemy is selected.” | Outline or bracket the selected target and communicate target name or action context when appropriate. Keep this tied to actual target selection.<br>**Verify:** Check multiple targets, deselection, out-of-range and failed target acquisition. |
| [![With the key, press E to unlock. Otherwise the prompt says where to start looking.](../assets/game-huds/term-interaction-prompt.png)](../assets/game-huds/term-interaction-prompt.png) | **Interaction prompt**<br>“Tell me what key to use near a door.” | A context-specific control glyph and action label. Map to the active input scheme; make press vs hold explicit.<br>**Verify:** Check unavailable actions, remapping, input changes and interaction distance. |

### Actions and feedback

| Illustration | Term and user language | Build and verify |
|---|---|---|
| [![The shield in slot 2 has a selection border. Slot 4 has an empty outline.](../assets/game-huds/term-hotbar.png)](../assets/game-huds/term-hotbar.png) | **Hotbar**<br>“Give me slots for quick tools or spells.” | An ordered set of quickly accessible actions or items, with explicit assigned shortcut, selection and unavailable states.<br>**Verify:** Check empty slots, changing assignment, selection after respawn and controller navigation. |
| [![Pushing right from the neutral center highlights the shield in a four-way wheel.](../assets/game-huds/term-radial-menu.png)](../assets/game-huds/term-radial-menu.png) | **Radial menu**<br>“I want a weapon wheel.” | An action palette organized in sectors around an origin. Show selected segment, available choices and an alternate navigation method when feasible.<br>**Verify:** Check stick dead zone, keyboard/touch alternatives, cancellation and repeated opening. |
| [![A stun interrupts Restoration. The casting bar clears and no healing occurs.](../assets/game-huds/term-cast-bar.png)](../assets/game-huds/term-cast-bar.png) | **Cast bar**<br>“Show how long the spell takes to use.” | A determinate timer for an ongoing action, distinct from a cooldown. Communicate interruption and completion, using the actual game rules.<br>**Verify:** Check cancellation, moving, stun, latency and immediate spells. |
| [![Release F early to reset. A full new hold completes the action.](../assets/game-huds/term-hold-progress.png)](../assets/game-huds/term-hold-progress.png) | **Hold progress**<br>“Hold the button to interact.” | A temporary progress signal for a continuous input action, paired with the action label and a remappable alternative where practical.<br>**Verify:** Check release reset, interrupted action, success and input accessibility. |
| [![A confirmation briefly reads Map saved, then disappears. The map stays in the journal.](../assets/game-huds/term-toast.png)](../assets/game-huds/term-toast.png) | **Toast notification**<br>“Pop up a quick notice when I collect something.” | A temporary message confirming a meaningful state change without taking focus away from gameplay. Coalesce repeated events and retain important info elsewhere.<br>**Verify:** Check message stacking, duration, notification storm and dismissal. |
| [![After a right turn, a previously head-on threat is shown on the left.](../assets/game-huds/term-damage-direction.png)](../assets/game-huds/term-damage-direction.png) | **Damage direction indicator**<br>“Tell me which side I was hit from.” | A directional signal aligned to attacker or impact direction, paired with a meaningful cue. Render from actual game events and provide accessible sensory alternatives.<br>**Verify:** Check camera turn, rear impact, overlapping impacts and reduced effects. |
| [![A normal hit removes 16 points. The larger critical-hit label shows 32.](../assets/game-huds/term-damage-number.png)](../assets/game-huds/term-damage-number.png) | **Floating damage number**<br>“Show hits or crits above enemies.” | A short spatial number representing applied damage or healing, with a different shape/label for critical results. Use the actual accepted damage value.<br>**Verify:** Check pooling, motion reduction, dense combat and object destruction. |
| [![A sprint control has an available outline, a selected fill and a labeled locked state.](../assets/game-huds/term-state-indicator.png)](../assets/game-huds/term-state-indicator.png) | **Control state indicator**<br>“Make it clear when a button is disabled or selected.” | Use distinct appearances and meaningful messages for idle, focus, selected, active, cooldown and unavailable states. Preserve non-color cues.<br>**Verify:** Check all supported input methods, accidental activation and selection after disabled. |

### Layout, controls and responsive sizing

| Illustration | Term and user language | Build and verify |
|---|---|---|
| [![A dashed inset keeps essential phone controls clear of the cutout and system gesture area.](../assets/game-huds/term-view-safe-zone.png)](../assets/game-huds/term-view-safe-zone.png) | **Safe zone / safe area**<br>“Keep UI away from notches, TV edges and corners.” | An inset usable rectangle accounting for platform display and system overlays. Position critical UI relative to safe bounds.<br>**Verify:** Check consoles, phones, rotations and user-adjustable safe zones. |
| [![Two different view widths preserve the top and right margins of the same readout.](../assets/game-huds/term-anchors.png)](../assets/game-huds/term-anchors.png) | **Anchors**<br>“Keep health on the left when the screen changes.” | Reference points or edges used to position a component as its parent changes dimensions. Use alignment and offsets intentionally.<br>**Verify:** Check 4:3, 16:9, ultrawide and mobile layouts. |
| [![The map label and its backing both grow when UI scale increases from 100 to 150 percent.](../assets/game-huds/term-dpi-scaling.png)](../assets/game-huds/term-dpi-scaling.png) | **DPI / UI scaling**<br>“Let people make everything larger without overlap.” | Scale presentation in relation to device resolution, intended physical size and player preference. Let containers resize and reflow.<br>**Verify:** Check scale extremes, text wrapping, focus and available gameplay area. |
| [![A nine-region panel widens at the center and keeps the same corner curves.](../assets/game-huds/term-nine-slice.png)](../assets/game-huds/term-nine-slice.png) | **Nine-slice / 9-patch**<br>“Stretch a fancy frame without wrecking corners.” | Split a border texture into fixed corners, stretchable edges and a fillable center. Choose margins that preserve the authored detail.<br>**Verify:** Check smallest/largest panel states, aspect and texture sampling. |
| [![A quit confirmation overlays the menu which overlays the game. Only the dialog is active.](../assets/game-huds/term-z-order.png)](../assets/game-huds/term-z-order.png) | **Z-order / layering**<br>“Keep tooltips above windows and things behind the HUD.” | A controlled visual stacking order, with world scene, HUD, modal and urgent labels ordered by purpose. Align input capture with the visible modal.<br>**Verify:** Check focus and clicks when multiple overlays open. |
| [![The focus outline sits on Gear between Map and Journal, with arrows showing navigation.](../assets/game-huds/term-focus-ring.png)](../assets/game-huds/term-focus-ring.png) | **Focus ring / focus graph**<br>“Make controller buttons highlight properly.” | An explicit visible focused control and logical keyboard/gamepad movement between controls. Preserve and restore focus around overlays.<br>**Verify:** Check every screen with keyboard/controller, back action and disabled items. |
| [![An example tap outside the visible plus icon lands inside the larger dashed touch area.](../assets/game-huds/term-touch-target.png)](../assets/game-huds/term-touch-target.png) | **Touch target**<br>“Make phone buttons bigger and easier to hit.” | An interactive hit region sized and separated for useful physical touch, often larger than its icon. Avoid conflicts with neighboring actions.<br>**Verify:** Test device reach, simultaneous touch and system gestures. |
| [![A landscape layout stacks its labels in portrait while the touch button keeps its size.](../assets/game-huds/term-responsive-layout.png)](../assets/game-huds/term-responsive-layout.png) | **Adaptive HUD layout**<br>“Make the HUD actually fit different screens.” | Rearrange or reflow components by aspect ratio, input type and available safe space while preserving required information.<br>**Verify:** Test narrow, wide, ultra-wide, high UI scale and split-screen if supported. |

### Accessibility, data and performance

| Illustration | Term and user language | Build and verify |
|---|---|---|
| [![A pale 65-metre label disappears on bright terrain and becomes legible on a dark backing.](../assets/game-huds/term-contrast.png)](../assets/game-huds/term-contrast.png) | **Contrast**<br>“I can’t read the HUD when the background changes.” | Luminance separation between meaningful foreground and its actual composed background. Apply readable type, outline/backing and adjustable settings.<br>**Verify:** Measure representative gameplay states using platform guidance. |
| [![A caption identifies a bell ringing on the left. The following line attributes the speech to Lina.](../assets/game-huds/term-subtitles-captions.png)](../assets/game-huds/term-subtitles-captions.png) | **Subtitles / captions**<br>“Show dialogue and important sounds.” | Subtitles convey spoken dialogue; captions include important non-speech sound information. Offer readable backgrounds, speaker info and appropriate directional info.<br>**Verify:** Check overlap, reading time, actual sounds, speaker attribution and font/size options. |
| [![The same success has a check mark, a short chime and an optional vibration.](../assets/game-huds/term-multimodal-feedback.png)](../assets/game-huds/term-multimodal-feedback.png) | **Multimodal feedback**<br>“Make the hit feel clear even if I miss one cue.” | Pair meaningful visual information with audio and/or haptics, and include a useful visual/text or equivalent alternative when sound is critical.<br>**Verify:** Test muted audio, disabled vibration, reduced effects and color-vision settings. |
| [![A traveling effect is replaced by a stable check mark with the word Ready.](../assets/game-huds/term-reduced-motion.png)](../assets/game-huds/term-reduced-motion.png) | **Reduced motion / effects**<br>“Make it less flashy and easier on my eyes.” | Offer alternatives to nonessential movement, heavy blur, screen shake or flashes while preserving gameplay information and response.<br>**Verify:** Test frequent effects, repeated failure, motion off and default readability. |
| [![Health starts at 68. A 12-point healing event updates the display to 80.](../assets/game-huds/term-event-driven-updates.png)](../assets/game-huds/term-event-driven-updates.png) | **Event-driven updates**<br>“Update the HUD when something changes.” | Subscribe UI components to real gameplay state changes rather than rebuilding the entire display on every frame. Initialize, update, and unsubscribe cleanly.<br>**Verify:** Compare profiler results; ensure initial and reconnected states match authoritative data. |
| [![The North gate title stays cached as its timer changes from 13 to 12 seconds.](../assets/game-huds/term-widget-invalidation.png)](../assets/game-huds/term-widget-invalidation.png) | **Widget invalidation / caching**<br>“Make the fancy HUD lighter on performance.” | Cache stable layout or rendering work and refresh when relevant properties change. Profile caches, animation and memory costs in the actual engine.<br>**Verify:** Stress-test rapidly changing values and stale cached visual states. |
| [![Open follows the active binding from E to F after a remap, then to A on a controller.](../assets/game-huds/term-input-glyph.png)](../assets/game-huds/term-input-glyph.png) | **Input glyph / input mode**<br>“Use E on keyboard and A on controller automatically.” | Display the current action binding using the supported input scheme, not a hardcoded keyboard prompt. Update when bindings or device modes change.<br>**Verify:** Check remap, gamepad model, keyboard/gamepad switch and touch. |
| [![The Resume button grows to fit the German label Spiel fortsetzen.](../assets/game-huds/term-localization.png)](../assets/game-huds/term-localization.png) | **Localization / text expansion**<br>“Make long translated words fit.” | Allow room for translated labels, formatting, script direction and font glyphs, rather than baking critical text into art. Use localized strings and real units.<br>**Verify:** Check long strings, missing glyphs, text direction, numbers, and reading order. |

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
