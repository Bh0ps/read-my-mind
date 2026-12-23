# UI style taxonomy for websites, applications and games

Before choosing a visual treatment, check [the paired designs](design-clinic.md) and [recurring design problems](design-review.md) if the user dislikes a generic result. Keep the existing design system and requested aesthetic where they serve the task. Test a real action, a failure and an alternate input.

Use this reference when the user describes how an interface should look, feel or behave, asks to explore design directions, or refers to an unfamiliar visual style. Match the user's words and reference images to the closest design vocabulary, then apply relevant traits to the actual product and audience. These names are a practical vocabulary rather than a fixed taxonomy; hybrid styles are common.

Open the [interactive UI Style Atlas](../assets/ui-style-atlas.html) to compare 28 original, inspectable website/app and game UI specimens. Read the matching style card below for the visual language, implementation, accessibility and verification details; use the [game-art style atlas](art-styles.md) for world aesthetics and rendering.

Separate the design decisions:

- **Visual language:** typography, palette, materials, texture, imagery, shapes, elevation, iconography and motion. For a game, the world's rendering/art direction (e.g. low-poly, cel-shaded, photorealistic) is another concern that can inform UI styling without determining it.
- **Information architecture and layout:** content hierarchy, navigation, density, grid, screen-space HUD, minimap, inventories, menus or sensor/in-world displays.
- **Interaction:** controls, feedback, focus, touch targets, input handling, reading order, adaptive layouts, loading and error states.
- **Accessibility:** legibility, contrast, input alternatives, scaling, predictable behavior and motion preferences apply to every style. Accessibility options can also let a player adapt the presentation.

Choose a primary visual direction and the layout/interaction patterns that serve the product. Use current project assets, the user's approved reference work, and audience/task evidence to decide which elements to preserve. Find relevant implementation capabilities in the [tool directory](tool-directory.md) and professional guides for [web and apps](experts/web.md) or [games](experts/games.md). Inspect or prototype material choices in the actual context before extending them across the project.

The website/game headings identify where the samples are demonstrated. Visual styles can cross those boundaries: a game HUD can use claymorphism, glassmorphism or neo-brutalism, while a website can use pixel/retro, fantasy or futuristic visual language. Combine the chosen visual material and typography with the appropriate control layout, supported input and engine/browser implementation.

## Website and application styles

<a id="flat-minimal"></a>
### Worked website examples

Choose **Open website** on the first eight cards in the [offline atlas](../assets/ui-style-atlas.html). Start with a visitor's task. Follow it through the page, then use Inspect for a simplified diagram. For a finished site, use relevant imagery with a deliberate focal point, real constraints beside the action, supporting details below the fold and a clear outcome. Preserve the selection when switching views. Test long labels, empty and unavailable options, keyboard focus, narrow screens and the path back. Replace fictional content with verified client material.

Try switching to the studio before drafting an enquiry, adding two different grinds, reviewing an available slot, selecting a map pin, changing a coordinate, saving sets on both nights, pricing five annual seats or checking last dinner seating. These are local demonstrations. Connect and test live services separately when authorized.

The following embedded illustrative photos use the [Unsplash License](https://unsplash.com/license), separate from the code license. They do not depict the fictional businesses.

[Living room](https://images.unsplash.com/photo-1600210492486-724fe5c67fb0) · [Interior](https://images.unsplash.com/photo-1600607687920-4e2a09cf159d) · [House](https://images.unsplash.com/photo-1600585154340-be6161a56a0c) · [Beans](https://images.unsplash.com/photo-1447933601403-0c6688de566e) · [Coffee](https://images.unsplash.com/photo-1495474472287-4d71bcdd2085) · [Studio](https://images.unsplash.com/photo-1585747860715-2ba37e788b70) · [Mill Lane](https://images.unsplash.com/photo-1497366754035-f200968a6e72) · [Canal Yard](https://images.unsplash.com/photo-1497366811353-6870744d04b2) · [Concert](https://images.unsplash.com/photo-1470229722913-7c0e2dbbafd3) · [Dining room](https://images.unsplash.com/photo-1517248135467-4c7edcad34c4) · [Plate](https://images.unsplash.com/photo-1414235077428-338989a2e8c0)

Use the following eight fictional examples to match a visitor’s task. Open Inspect and use the button below the preview to compare the two states. Check what must change together and what stays stable. The previews simulate a state change without a backend. Keep the actual business data, brand and access needs of the current project.

### Architectural project index

“Let the extensions we built do the selling.” Pair a builder’s project drawing with scope, year and a specific enquiry. [Inspect this example](../assets/ui-style-atlas.html#site-build). Select **Show the next project**. The drawing, project number, scope and enquiry all change together.

- **Project folio** — Number and date orient a visitor in the work index. Preserve position when returning from project details.
- **Axonometric drawing** — Parallel building edges show the volume without a vanishing point. Label concept art and use permissioned project photos for claims about completed work.
- **Contextual enquiry** — The link identifies the kind of build. Carry the selected project into an editable enquiry and test back navigation.

### Product configurator

“Show me what I get and how much it costs.” Let a coffee buyer compare pack sizes without leaving the product. [Inspect this example](../assets/ui-style-atlas.html#site-coffee). Select **Select 1 kg**. The pack and price update from 250 g at €12 to 1 kg at €36.

- **Pack silhouette** — The packaging reflects the chosen weight. Keep approved artwork and actual variant proportions.
- **Variant group** — Only one pack size can be active. Use labeled radio inputs and explain unavailable options.
- **Price beside action** — The cost follows the selected product. Check currency, stock and cart line before checkout.

### Appointment scheduler

“Let people find a haircut after work.” Keep the date, local time and appointment duration visible during selection. [Inspect this example](../assets/ui-style-atlas.html#site-book). Select **Select 18:30**. The review step shows the selected time. A booking has yet to be confirmed.

- **Date context** — Time zone and appointment length sit beside the slots. Test daylight-saving changes in the venue’s zone.
- **Slot availability** — Unavailable times carry an explicit label. Recheck availability on submit and preserve entered details if the slot disappears.
- **Progressive commitment** — Selecting a time leads to review. Show confirmation only after a successful reservation.

### Map and list directory

“Find a nearby place to work.” Link each neighborhood map pin to a readable result with access details. [Inspect this example](../assets/ui-style-atlas.html#site-map). Select **Choose Canal Yard**. Pin 02 becomes active and the details switch to Canal Yard.

- **Linked map pins** — Numbers match the results in the list. Use stable identifiers even after sorting.
- **List alternative** — Both locations remain available as text. Provide equivalent keyboard navigation without dragging the map.
- **Place summary** — The selected venue includes access and cost. Keep focus on the activating control while announcing updated details.

### Developer documentation

“Just show me how to get a first result.” Put the smallest working example beside its output. [Inspect this example](../assets/ui-style-atlas.html#site-docs). Select **Switch to Python**. The language and code change while the result stays the same.

- **Section rail** — The current page is marked in the navigation. Expose the current page programmatically and preserve deep links.
- **Language tabs** — One task appears in two syntaxes. Run both snippets and keep focus on the active tab.
- **Expected result** — A visible output lets readers check progress. Show an error and recovery for invalid input in the full tutorial.

### Typographic festival poster

“Make it feel like a gig flyer, but let me see who plays Friday.” Give each night a bold, readable running order. [Inspect this example](../assets/ui-style-atlas.html#site-gig). Select **Show Saturday**. The date and both performers switch to the next night.

- **Display typography** — A large tightly spaced title carries the identity. Keep event details in live text and allow long names to wrap.
- **Day selector** — An inverted band separates the current day. Repeat the day in the schedule heading for assistive technology.
- **Running order** — Aligned times make the evening scannable. Use semantic times and test a delayed performance.

### Transparent pricing comparison

“Show a small team exactly what they’ll pay.” Compare the full cost of two plans across billing periods. [Inspect this example](../assets/ui-style-atlas.html#site-price). Select **Show annual billing**. Annual totals for a team of four replace the monthly amounts.

- **Billing switch** — The selected period stays visible. Update amounts and billing language together.
- **Comparison matrix** — Equivalent features share one row. Preserve plan names and row headers on narrow screens.
- **Total payable** — The amount due covers all four seats. Check seat changes, taxes and rounding against the pricing source.

### Bistro menu

“I want a neighborhood restaurant feel and a menu that’s easy to read on my phone.” Group dishes by service. [Inspect this example](../assets/ui-style-atlas.html#site-menu). Select **See dinner**. The serving hours, dishes and prices change together.

- **Letterpress identity** — Warm paper and italic serif type recall a printed menu. Keep body copy upright and test in outdoor light.
- **Service band** — Each menu has distinct hours. Avoid presenting a future service as currently open.
- **Price alignment** — A separate price column follows the dish name. Keep dish names and prices paired at large text sizes. Verify allergens separately.

### Flat Minimal

**Type:** Visual language and content hierarchy. **User clues:** clean, simple, uncluttered, modern, understated.

- Signature: generous negative space, few color roles, restrained graphics, a clear grid and prominent text hierarchy. Suitable for portfolios, services and task-focused products.
- Craft: solid surfaces, primarily square or slightly rounded controls, one strong action accent, neutral body palette and clean sans or serif headings. Use quick fades or direct state changes. Cards appear only where grouping is useful.
- Build/terms: CSS Grid/Flexbox, reusable components, semantic tokens, whitespace, affordance, flat 2.0, hierarchy and responsive typography; subtle depth or borders can communicate function.
- Check: ensure a first-time user can distinguish links/buttons, find the primary path, and identify focus, hover, pressed and disabled states. Test mobile wrapping and zoom rather than sacrificing labels or navigation for visual sparseness. [NN/g minimalism](https://www.nngroup.com/articles/characteristics-minimalism/), [Flat design usability](https://www.nngroup.com/articles/flat-design/)

<a id="soft-3d-claymorphism"></a>
### Soft 3D / Claymorphism

**Type:** Visual language. **User clues:** bubbly, puffy, squishy, toy-like, soft 3D buttons, clay, cheerful.

- Signature: inflated, rounded objects with tactile edges, softly modelled light and shadow, saturated or pastel surfaces and playful illustrative 3D objects. Ideal for a fun sign-up flow, creator tool or casual product.
- Craft: large rounded cards and buttons, pill chips, rounded type, image or icon accents, negative space and a consistent light direction. Subtle squish/bounce can signal interaction.
- Build/terms: layered CSS outset and inset shadows, highlights, corner-radius token, gradient, 3D render, matte material, rounded geometry; create original product/character illustrations with an appropriate visual tool when needed.
- Check: distinct functional controls despite decorative shapes, dark legible labels, stable elevation and pressed-state cues. Keep excessive shadows, heavy rendering and animation from affecting interaction; compare the intended viewport on lower-power hardware. [Smashing Magazine's CSS claymorphism guide](https://www.smashingmagazine.com/2022/03/claymorphism-css-ui-design-trend/), [Fluent elevation](https://fluent2.microsoft.design/elevation)

<a id="glassmorphism"></a>
### Glassmorphism

**Type:** Visual material. **User clues:** glass, frosted, translucent, blurred, floating panels, liquid glass aesthetic.

- Signature: translucent foreground surfaces with background blur, edge highlights, restrained gradients and purposeful layer depth. Use on floating navigation, media controls, overlays or selected panels.
- Craft: content beneath the surface remains recognizable; tinted neutral glass, readable type, clear boundaries and fallback opaque surfaces. Keep motion fluid but subordinate to navigation and feedback.
- Build/terms: web `backdrop-filter`, opacity, scrim, saturation, z-order, fallback and background contrast; use native platform material APIs where the actual target supports them. Apple Liquid Glass is a specific native material with its own guidelines.
- Check: verify contrast on representative bright, dark and busy content, focus visibility, scroll performance and settings that reduce transparency/motion. Keep critical labels independent of the backdrop. [NN/g glassmorphism](https://www.nngroup.com/articles/glassmorphism/), [Apple materials](https://developer.apple.com/design/human-interface-guidelines/materials), [MDN backdrop-filter](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/backdrop-filter)

<a id="neumorphism"></a>
### Neumorphism

**Type:** Visual material. **User clues:** raised or pressed-in controls, embossed, soft UI, carved from the same material.

- Signature: mostly monochromatic surfaces whose edges appear raised or recessed into a shared solid background, using opposing highlights and shadows.
- Craft: subtle lighting, rounded geometry, quiet labels and selective accent color for status. Use relief to communicate physical metaphor and explicit indicators for actual buttons, switches and selected states.
- Build/terms: dual box shadows, inset/outset, consistent light direction, relief, semantic color tokens; pair shadows with borders, visible focus rings and filled primary actions when appropriate.
- Check: low-contrast borders and similar raised/noninteractive shapes can confuse users. Test control boundaries, label contrast, disabled/selected state and whether a first-time user knows where to tap. [NN/g skeuomorphism and neumorphism](https://www.nngroup.com/articles/skeuomorphism/)

<a id="neo-brutalism"></a>
### Neo-brutalism

**Type:** Visual language. **User clues:** bold, blocky, punchy, rebellious, heavy outlines, retro-modern, poster-like.

- Signature: strong black or contrasting outlines, bright color blocks, offset hard shadows, confident oversized text and an intentionally raw but structured grid.
- Craft: prominent bordered cards, chunky inputs/CTAs, distinctive display fonts, contrasting accents, open layout, crisp component states. Motion can be snappy or slight positional shifts on press.
- Build/terms: thick strokes, hard `box-shadow`, color blocking, bold grotesk or monospace, modular grid, border tokens and visible active states.
- Check: preserve top-level hierarchy rather than letting every element shout. Test actual text contrast in saturated combinations, keyboard focus, reflow and whether offset shadows interfere with controls or overflow. [NN/g neobrutalism](https://www.nngroup.com/articles/neobrutalism/)

<a id="editorial-luxury"></a>
### Editorial / Luxury

**Type:** Visual language and composition. **User clues:** premium, expensive-looking, magazine, gallery, architectural, elegant, sophisticated.

- Signature: striking photography, deliberate asymmetry, strong headline-to-content distinction and restrained, highly considered visual details.
- Craft: wide gutters, curated imagery, large editorial serif paired with legible body sans or serif, cream/ink or other restrained brand colors, fine rules, sparse CTAs, and composed image/text spreads. Let imagery and typography convey quality while practical information stays easy to find.
- Build/terms: responsive CSS grid, fluid type with `clamp()`, typographic scale, image art direction (`picture`/`srcset`), baseline rhythm, crop, editorial grid, white space and slow/subtle transitions.
- Check: hierarchy and call-to-action visibility at desktop and mobile, readable long-form copy, image relevance/authenticity, responsive crops and font/image loading. Avoid decorative luxury treatment that obscures a service, price or action. [NN/g visual-design principles](https://www.nngroup.com/articles/principles-visual-design/), [Apple layout](https://developer.apple.com/design/human-interface-guidelines/layout)

<a id="playful-colorful"></a>
### Playful / Colorful

**Type:** Visual language. **User clues:** happy, poppy, cheerful, quirky, energetic, friendly, fun.

- Signature: expressive accents, original illustration, distinctive rounded shapes, generous scale and positive visual feedback.
- Craft: limited but vibrant palette, clear neutral content surfaces, readable rounded or bold type, expressive icons, rounded containers or banners, animated celebrations after real milestones. Choose an adult, youthful or family-oriented treatment from evidence about the audience.
- Build/terms: palette tokens, semantic color, original illustration, decoration layer, microinteraction, spring easing, transform, icon system and reduced-motion alternatives.
- Check: distinguish brand/color expression from errors, success and selection; make text and icons readable, avoid continuous motion, and verify core interactions still feel clear in grayscale and with animation disabled. [Android color guidance](https://developer.android.com/design/ui/mobile/guides/styles/color), [Fluent motion](https://fluent2.microsoft.design/motion/)

<a id="skeuomorphic-retro"></a>
### Skeuomorphic / Retro

**Type:** Visual language using physical or historical metaphors. **User clues:** old-school, analogue, paper, leather, mechanical, real knobs, retro computer.

- Signature: familiar object metaphors, inset panels, mechanical-looking controls, materials or period-specific typography and interface details.
- Craft: use texture, bevels, highlights and shadows to clarify the meaning of controls. Fit the metaphor to the product: tactile dials for an audio interface, paper-like panels for a journal, or an original period-inspired desktop layout. Provide native-feeling input and state feedback.
- Build/terms: bevel, gradient, material texture, scroll or dial affordances, reusable stateful controls, vector/raster assets, custom fonts with fallbacks.
- Check: metaphor makes function clearer rather than requiring users to imitate a physical gesture unnecessarily. Test keyboard/touch alternatives, label legibility, load time and real interaction states. [NN/g skeuomorphism](https://www.nngroup.com/articles/skeuomorphism/)

<a id="data-rich-dashboard"></a>
### Data-rich Dashboard

**Type:** Information layout and application interaction pattern. **User clues:** control center, admin portal, overview, command center, professional analytics, everything in one place.

- Signature: structured high- or medium-density information, easy scanning, drill-downs, data tables, key metrics and consistent navigation. Pair with a separate visual language such as minimalist, Material or Fluent.
- Craft: stable side or top navigation, relevant filters, KPI summaries derived from real data, charts with labels/units, sorted tables and clear actions, restrained semantic accent, tabular numerals, compact but readable typography. Keep secondary detail behind drill-downs.
- Build/terms: data-driven components, semantic HTML tables/grid, responsive dashboard, status tokens, server/client filtering, pagination or virtualization as warranted, chart legend, axis, accessibility, skeleton and empty states.
- Check: reconcile actual displayed data, sort/filter/navigation results, loading/error/empty states, keyboard traversal, chart alternatives and narrow-screen usability. Keep decoration from consuming working space. [Carbon data-table guidance](https://www.carbondesignsystem.com/building-blocks/core/components/data-table/guidelines), [Fluent tokens](https://fluent2.microsoft.design/design-tokens)

<a id="material-style-layered-ui"></a>
### Material-style Layered UI

**Type:** Design-system-inspired visual and interaction language. **User clues:** polished native app, clear surfaces, organized cards, app-like controls, clean Google-like feel.

- Signature: well-defined component family, purposeful elevation/tonal surfaces, consistent shape and type roles, semantic colors, visible states, adaptive navigation.
- Craft: buttons, chips, text fields, dialogs, nav rail/bar, sheets and other components share a coherent theme. Restrained dynamic or expressive accent colors and motion cue hierarchy, selection, and transitions.
- Build/terms: Material 3 color scheme, typography scale, shape theme, tonal/shadow elevation, state layer, semantic tokens; prefer the existing platform's appropriate component system and adapt original styles consistently.
- Check: light/dark and applicable high-contrast variants, state behavior, focus, accessibility, layout adaptation, role-based color contrast and consistency of component overrides. Reproduce the principles rather than a proprietary app's exact appearance. [Android Material 3](https://developer.android.com/develop/ui/compose/designsystems/material3), [Fluent tokens](https://fluent2.microsoft.design/design-tokens)

<a id="cinematic-immersive-web"></a>
### Cinematic / Immersive Web

**Type:** Visual direction and storytelling interaction. **User clues:** video-game-like website, cinematic, cinematic scrolling, parallax, immersive storytelling, reveal on scroll.

- Signature: full-bleed imagery or video, distinct scenes, scale contrasts and paced transitions tied to an understandable narrative or product demonstration.
- Craft: purposeful shot composition, responsive focal crops, legible overlays, a clear navigation/CTA path, simple grid for text and facts. Smooth reveals or parallax emphasize transitions instead of controlling the user's scroll unnaturally.
- Build/terms: responsive media, compression, lazy loading, sticky sections, scroll-driven and scroll-triggered animation, transforms, intersection observation, optional purposeful WebGL/3D, reduced-motion alternative.
- Check: scroll forwards/backwards, deep links, keyboard access, mobile text/controls, reduced-motion behavior, load metrics and frame smoothness. Ensure users reach critical content with animations unavailable. [MDN scroll-driven animation](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Scroll-driven_animations), [MDN motion preferences](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-motion)

## Game UI styles and interaction patterns

Game interfaces may mix several different presentation modes. A screen-space HUD overlays the view; a fictional in-world display can also exist as a diegetic object. A waypoint shown at a 3D location but invisible to characters is spatial and non-diegetic; a screen tint communicating hurt can represent an in-fiction condition without a physical display. Select a mode for each needed player cue, keeping critical information detectable at the time it matters. [Empirical comparison of game information displays](https://www.yorku.ca/mack/ec2018.pdf)

For engine-specific implementation, use the actual project and current maintained documentation: [Roblox UI overview](https://create.roblox.com/docs/ui), [Unity UI](https://docs.unity3d.com/Packages/com.unity.ugui@latest/), [Godot UI](https://docs.godotengine.org/en/stable/tutorials/ui/index.html), [Unreal widget components](https://dev.epicgames.com/documentation/unreal-engine/widget-components-in-unreal-engine).

<a id="minimal-tactical-hud"></a>
### Minimal Tactical HUD

**Type:** Screen-space interaction/layout pattern, often with a restrained military or cinematic visual direction. **User clues:** subtle game overlay, leave the world visible, tactical, immersive, only show what matters.

- Signature: small purposeful meters or objective/compass cues near screen edges, predictable crosshair or contextual prompts, clear center view, details revealed when needed.
- Craft: compact, readable type, simple icons, neutral/higher-contrast colors for critical states, minimal outlines/backplates and short fades. Use a limited accent for threat or resource changes without relying on color alone.
- Build/terms: anchored HUD, reticle, objective tracker, health/ammo meters, contextual visibility, radial action menu, state binding, safe zones and theme tokens.
- Check: play representative traversal, combat and pause/resume sequences; ensure urgent state is visible against bright/dark scenes and after damage or depletion, no input prompts cover the target, and UI scale/focus works across supported input modes. [Roblox HUD tutorial](https://create.roblox.com/docs/tutorials/use-case-tutorials/ui/create-hud-meters), [Xbox contrast guidance](https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-102-contrast)

<a id="diegetic-hud"></a>
### Diegetic HUD

**Type:** In-fiction and world-space interaction pattern. **User clues:** I want the character's watch to show health, car dashboard, computer terminal in the world, no obvious overlay.

- Signature: functional information presented using instruments, displays or objects that make sense within the game's world.
- Craft: readable gauges, displays or icons integrated into original props with a coherent material, lighting and in-world typography. Keep needed screen-space fallback cues where the scene or camera can obscure critical information.
- Build/terms: world-space canvas/widget, billboard, `SurfaceGui` or `BillboardGui` in Roblox, Unreal Widget Component, interaction raycast or appropriate proximity prompt, facing, occlusion, render texture and redraw rate.
- Check: test viewing distance/angle, camera movement, object occlusion, lighting, interaction reach, frame cost and legibility during normal gameplay. Compare success at tasks using world-space presentation versus a conventional cue where appropriate. [Roblox UI](https://create.roblox.com/docs/ui), [Unreal Widget Components](https://dev.epicgames.com/documentation/unreal-engine/widget-components-in-unreal-engine), [Game UI comparison](https://www.yorku.ca/mack/ec2018.pdf)

<a id="pixel-retro-game"></a>
### Pixel / Retro Game

**Type:** Visual language. **User clues:** 8-bit, 16-bit, arcade, pixel font, old console.

- Signature: deliberately limited-resolution sprites, crisp stepped edges, blocky panels, simple meters, bright or constrained palettes and period-inspired composition.
- Craft: consistent pixel scale, original sprite atlas and icons, restrained decorative pixel type with readable text alternatives, strong outlines, frame-based motion when desired. Slot bars, score, lives or collectible icons suit the genre.
- Build/terms: sprite sheet, pixel snapping, nearest-neighbor filtering, integer scaling, bitmap font, base resolution, UI stretch mode, nine-slice when pixel fidelity permits; use engine-supported pixel art workflows.
- Check: test multiple resolutions and aspect ratios for blur, uneven pixels, clipping and small text. Verify menus and focus with modern inputs and UI scaling; keep the sprite aesthetic independent of necessary readability settings. [Godot multiple resolutions](https://docs.godotengine.org/en/stable/tutorials/rendering/multiple_resolutions.html), [Unity Pixel Perfect](https://docs.unity3d.com/Packages/com.unity.2d.pixel-perfect@5.1/manual/index.html)

<a id="fantasy-rpg"></a>
### Fantasy RPG

**Type:** Art-directed visual language and inventory/action-system pattern. **User clues:** medieval, magical, dungeon, mythical, ancient book, adventurer.

- Signature: carved/forged/inked surfaces, original ornamental iconography, equipment slots, quest journals, ability hotbars and status meters matching the world's aesthetic.
- Craft: restrained warm metal, stone, wood or parchment motifs, a distinct display face for headings, highly readable body text, purposeful item rarity markers and rune/magic accents. Transitions can evoke opening or revealing a field journal without delaying action.
- Build/terms: nine-slice panels, original item/ability sprites and icon atlas, rarity token, tooltip, inventory grid, hotbar, drag/drop, equipment slots, focus navigation and game-state binding.
- Check: use real item lengths, localization, very full inventories, controller/keyboard/touch paths and colorblind-safe rarity indicators. Verify readability in gameplay and menus while preserving genre identity. [Roblox UI/UX](https://create.roblox.com/docs/production/game-design/ui-ux-design), [Godot UI](https://docs.godotengine.org/en/stable/tutorials/ui/index.html)

<a id="sci-fi-holographic"></a>
### Sci-fi / Holographic

**Type:** Visual language with optional world-space implementation. **User clues:** futuristic, hologram, scanner, spaceship, glowing, heads-up display, cyber aesthetic.

- Signature: angular or carefully rounded geometry, luminance accents on dark surfaces, thin precise linework, modular information, telemetry or sensor motifs.
- Craft: one restrained luminous hue and accent, neutral dark or transparent panels with readable text, coherent type and numeric styles, sparing scanning/reveal movement. Distinguish interactive controls, real data and decorative geometry.
- Build/terms: emissive material, glow/bloom, holographic shader when supported, masks, gradients, vector/sprite UI, radial gauge, world-space widgets or screen overlays; use engine-specific rendering carefully.
- Check: readability against high contrast scenes and under different bloom/exposure settings, active/control states, low-end performance, color-independent status and reduced visual effects; avoid strobing or color-only telemetry. [Xbox contrast](https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-102-contrast), [Xbox accessibility guidelines](https://docs.xbox.com/build/game-principles/accessibility/xbox-accessibility-guidelines)

<a id="mobile-touch-hud"></a>
### Mobile Touch HUD

**Type:** Input and responsive gameplay layout, compatible with any visual style. **User clues:** mobile game buttons, controls are too small, thumbs cover everything, phone version awkward.

- Signature: reach-aware movable or appropriately anchored touch controls, uncluttered view, clear touch feedback, safe area-aware objective and status indicators and adaptive layout.
- Craft: accessible physical touch sizing, visual hit/disabled states, left/right zones for common movement/action, visible labels/icons as appropriate, good contrast and reserved room for device/platform overlays.
- Build/terms: touch regions, virtual joystick, press/hold gestures, `ScreenInsets`/safe area, adaptive layout, anchors, `UDim2` scale/offset, `UIScale`, layout containers, input abstraction, orientation and device simulation.
- Check: test touch emulation and actual devices where possible, common hand sizes/positions, simultaneous controls, notches, orientation, aspect ratios, platform controls, and input-mode transitions. Verify menus and feedback under real gameplay. [Roblox adaptive design](https://create.roblox.com/docs/production/publishing/adaptive-design), [Roblox HUD safe areas](https://create.roblox.com/docs/tutorials/use-case-tutorials/ui/create-hud-meters)

<a id="competitive-esports-hud"></a>
### Competitive / Esports HUD

**Type:** Information-priority and fast-decision layout. **User clues:** serious multiplayer, competitive, speed, scoreboard, tactical statistics, spectator overlays.

- Signature: strong at-a-glance team/score/time/status information, stable placement, crisp alignment, minimal attention-diverting effects and reliable state change cues.
- Craft: concise readable text and tabular digits, restrained graphic separators, meaningful team colors with names or shapes, compact scores/resource/action indicators and focus on essential information at the player's point of action. Spectator data follows its separately defined purpose.
- Build/terms: state-driven HUD, score/timer, team identifiers, map markers, anchored overlays, event-driven updates, spectator mode, localization, adaptive layout and performance profiling.
- Check: compare active play under high activity, score changes, disconnection/latency or round reset as relevant. Ensure indicators remain accurate, visible and decipherable without color, and preserve a consistent gameplay view across supported sizes. [Roblox UI/UX](https://create.roblox.com/docs/production/game-design/ui-ux-design), [Xbox UI navigation](https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-112-ui-navigation)

<a id="cozy-casual-game-ui"></a>
### Cozy / Casual Game UI

**Type:** Visual language and low-friction interaction style. **User clues:** cozy, cute, calm, friendly, soft cartoon, satisfying casual game, playful inventory.

- Signature: warm/pastel or gentle saturated palette, hand-drawn or rounded original icons, comfortable spacing, familiar cues and small celebratory touches.
- Craft: gentle panels and illustrated buttons, clear resource or task trackers, readable friendly type, tactile state feedback, calm easing and audio/haptic feedback where appropriate. Preserve contrast for essential text and controls.
- Build/terms: reusable rounded components, original icon sheet, image-based or theme-based panels, state tokens, gentle tween/microinteraction, accessible animation alternatives and input prompts.
- Check: first-time play without instruction, clear economy/task feedback, reduced motion, small devices, long labels and no unintended repeated animations. Verify that controls remain distinct from decoration. [Roblox UI/UX](https://create.roblox.com/docs/production/game-design/ui-ux-design), [Fluent motion](https://fluent2.microsoft.design/motion/)

<a id="accessible-adaptive-game-ui"></a>
### Accessible / Adaptive Game UI

**Type:** Cross-cutting interaction and presentation strategy. **User clues:** readable, everyone can play, larger buttons or text, avoid eye strain, controller support, motion options.

- Signature: predictable hierarchy and interaction, legible controls, customization of presentation when feasible, and redundant cues. Can preserve a richly styled visual identity.
- Craft: adjustable UI/text scaling, readable fonts/backplates, logical menu navigation and focus, subtitles/captions as relevant, non-color cues, clear prompts matching available input, reduced-motion and other meaningful accessibility options.
- Build/terms: scalable text, contrast, focus graph and highlight, input remapping, keyboard/gamepad selection, narration/accessible labels where supported, safe area, accessibility settings and localization.
- Check: traverse all relevant menus and key gameplay flows using supported input modes, larger text, different displays, contrast settings, color-independent cues, reduced effects and applicable narration tools. Test actual usability and disclose platform-specific limitations. [Xbox accessibility guidelines](https://docs.xbox.com/build/game-principles/accessibility/xbox-accessibility-guidelines), [Roblox adaptive design](https://create.roblox.com/docs/production/publishing/adaptive-design)

## What “interactive” can mean

Interactivity describes behavior and feedback. Choose a pattern that solves a real user task, then use the selected visual style to make it understandable. These techniques work across most of the examples above.

| The user says | Technical terms and implementation options | What to check |
|---|---|---|
| “Make buttons feel satisfying / like they're being pressed” | Microinteraction, tactile pressed state, scale/translation, inset shadow, easing, spring/tween, audio/haptics where supported. | Press, release, keyboard activation, disabled and loading states; motion never delays the action. |
| “Cards move or react to me” | Pointer interaction, hover/focus state, 3D transform, perspective/tilt, highlight, state-driven animation, reduced-motion alternative. | Mouse, keyboard and touch still expose the same functions. Movement avoids disorientation and clipping. |
| “I want a cinematic scroll / make things come alive as I scroll” | Scroll-driven animation, parallax, sticky layout, intersection observer, timeline, reveal, native scroll/link navigation. | Mobile scroll, browser history and keyboard order remain usable; performance and reduced motion are verified. |
| “Make it feel like you're inside the menu / hologram in the world” | World-space UI, diegetic display, projected or 3D panel, screen-space HUD, camera-relative transform, depth/occlusion. | Readability, perspective, interaction hit detection, accessibility fallback, actual gameplay camera and device behavior. |
| “Let me move things around” | Drag-and-drop, sortable list, snap/drop zones, pointer capture, layout state, undo and keyboard alternatives. | Reordering via supported input modes, clear feedback, cancelled action, state persistence and error recovery. |
| “Show me the numbers changing when I click” | State management, filter/sort, query parameters, data binding, interactive chart, responsive updates, loading/empty/error states. | Results reflect real data, filters are reversible, buttons and values are accessible, and underlying calculations reconcile. |
| “Tabs or menus should open smoothly” | Tabs, accordion, disclosure, modal/dialog, drawer, focus trap/restoration, spring or transition, z-index/stacking context. | Correct navigation, Escape/back behavior, focus return, touch and keyboard use, content stays accessible when animation is disabled. |
| “I want controls to feel native on phone/controller” | Input mapping, virtual controls, navigation graph, focus ring, safe-area insets, orientation, gesture handling, input prompts. | Actual supported input modes and viewports; test interaction during gameplay and device changes. |
| “Make the UI feel alive but not distracting” | Event-driven feedback, motion hierarchy, state transitions, progress indicators, particle or celebratory accent, reduced effects. | Motion reinforces meaning and is bounded; test repeated transitions, attention, frame time and low-power modes. |

## Shared implementation and verification

- Make surfaces, borders, typography, spacing, states, icons and motion consistent using the project's existing component/theme system or semantic design tokens. Token roles such as primary action, neutral surface, error and text are meaningful across styles. [Fluent design tokens](https://fluent2.microsoft.design/design-tokens)
- For a website or web app, use relevant WCAG 2.2 criteria as part of testing: minimum contrast for normal and large text (4.5:1 and 3:1 respectively at AA), adequate non-text contrast where required, visible focus, meaningful labels, keyboard navigation, reflow and pointer targets (SC 2.5.8 defines a 24×24 CSS px minimum with specified exceptions). Test actual text over representative backgrounds and use larger targets for practical usability as appropriate. Respect motion preferences. [WCAG 2.2](https://www.w3.org/TR/WCAG22/), [MDN reduced motion](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-motion)
- For games, use relevant platform-specific expectations for focus, input, display size/scale, contrast, accessibility, screen/touch safe areas and performance. Gameplay views can change rapidly, so test actual cues in ordinary and stress conditions. The [Xbox Accessibility Guidelines](https://docs.xbox.com/build/game-principles/accessibility/xbox-accessibility-guidelines) are practical game accessibility guidance. They do not establish conformance to a legal standard by themselves.
- Verify with the project's available render or game run, before/after screenshots, real interactive flows and target sizes; use profiling for expensive effects, animation, or frequently updated widgets. Distinguish visual evidence, technical tests and user satisfaction. Where an effect or control exists only in a concept screenshot, implement and test the actual state changes before calling it a working design.
