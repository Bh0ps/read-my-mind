# Game art styles and visual direction

A style example is useful for material, composition and light. Keep the project’s own subjects and world rules. Test focal clarity under the actual camera, movement, time of day and [HUD](game-huds.md). For repetitive compositions, use the [design review](design-review.md).

Use this reference when the user describes how a game should look, asks for an art style, shows an aesthetic reference, or wants help identifying the terminology. The five boards contain original generated illustrations to help distinguish the styles. They are art-direction references, not playable scenes or evidence that any engine achieved the look.

Open the [interactive Game Art Style Atlas](../assets/game-art-style-atlas.html) to browse the 20 scenes, inspect the three close-ups per style, and view their technical breakdowns. For a specific request, read the matching style section and inspect its board or corresponding atlas card. Use the [UI style reference](ui-styles.md) separately when the request involves menus, HUDs, controls or website interfaces.

Separate the **world aesthetic** (its visual culture, period and materials), **rendering technique** (how colors and light are produced), **asset medium** (sprites, meshes, voxels, painted images) and **projection** (camera and composition). A steampunk world can be pixel art, hand-painted 3D or photorealistic. Isometric projection can depict any of them. Use the user's words, reference images, previously approved work, current platform and intended viewing distance to choose a coherent combination.

## Board 1 — Worldbuilding aesthetics

![Four worldbuilding aesthetics: steampunk, dieselpunk, solarpunk, cyberpunk](../assets/art-styles/board-01.png)

Quadrants (top left, top right, bottom left, bottom right): steampunk, dieselpunk/retrofuturism, solarpunk, cyberpunk.

### Steampunk — steam-powered industrial fantasy

- **Signature:** ornate Victorian-inspired silhouettes, wrought-iron arches, visible mechanisms, copper tubes, brass fittings, boiler rivets, pressure gauges, dials, valve wheels, wood and leather. Use layered circular and arched forms against strong building masses; brown, antique gold, charcoal and muted teal/patina. Warm lamps, furnace glow and cool atmospheric steam establish depth.
- **Build:** modular boilers, pipes, gears, architecture and props; distinguish fine detail in normal/height maps from important silhouette geometry. Use PBR metal/roughness or painted materials, instanced trim, restrained particles. Use perspective close enough to appreciate the craft or orthographic for a readable mechanical diorama.
- **Glossary:** patina is surface oxidation/aging; trim sheet is a shared texture strip for repeating details; emissive is a light-looking material input; silhouette is a recognizable outline. Build believable assemblies; do not attach random gears to everything. Inspect mechanism scale, metal versus wood, steam readability, visible routes, draw calls and translucent-particle overdraw.

### Dieselpunk / retrofuturism — industrial machine-age futures

- **Signature:** aerodynamic housings, articulated machinery, streamlined vehicles, bold Art Deco geometric ornament, riveted or welded steel, enamel, analog control panels, ribbed cooling grilles and utilitarian signage. Dusty olive, cream, warm gray, rust, black and strategic signal colors. Strong shapes, stepped geometry, angled planes and pronounced directional shadows.
- **Build:** derive shapes from the referenced era, use Blender or native modular building tools, bevel hero edges, paint decals and material wear in a shared atlas/palette. Use a composed perspective street view or orthographic vehicle/space view; choose local light and haze suited to actual gameplay.
- **Glossary:** Streamline Moderne describes machine-age aerodynamic curves; Art Deco describes geometric ornament; decal is an applied surface marking. Retrofuturism is broader than dieselpunk and can embrace other imagined periods. Check readable vehicle scale, surface variation and contrast; excessive grime, repetitive rivets and oversized effects can obscure all detailing.

### Solarpunk — hopeful ecological future

- **Signature:** terraces, living walls, curated vegetation, solar roofs, rainwater canals, wind systems, recycled building elements, curved shelters and open communities. Warm daylight, green foliage, pale stone, buff earth, honey wood, terracotta and clear cyan. Organic natural contours balance repeatable architecture; signs of actual energy, water and transport systems make the world credible.
- **Build:** modular planters/panel kits, believable vegetation placement, natural resources as readable environmental storytelling. Use instancing, appropriate vegetation LODs, baked/real-time sunlight and filtered green bounce where the renderer permits. Elevated or street-level camera showcases walkable human-scale spaces.
- **Glossary:** biophilic design integrates nature into spaces; green infrastructure is ecological systems serving a built environment; LOD is level of detail. Avoid a random jungle on top of generic futuristic buildings. Verify vegetation does not block navigation, verify shadows and transparency budget, and test day/night and camera routes.

### Cyberpunk — high-tech urban dystopia

- **Signature:** vertical layered cities, narrow streets, cables, dense signage, service robotics, worn metal and concrete, holographic interfaces, optical glass, urban rain and reflections. Near-black ground, saturated cyan, magenta and amber accents, with local color contrast separating routes and focal points. Combine rectilinear megastructures with surgical shapes and luminous surface strips.
- **Build:** reusable facade and street kits, signs with original iconography, emissive masks, selective bloom, wet roughness variation, supported reflections, optional localized fog and particles. Perspective walk-through often conveys vertical scale. Use engine quality tiers and preserve readability on low settings.
- **Glossary:** bloom spreads bright highlights; emissive masks define glowing surface regions; color bleed is indirect reflected coloration; reflected light is distinct from a glowing material. Avoid universal neon, illegible signs, blown-out bloom or relying on expensive real-time reflections throughout. Check UI/text visibility, night navigation, transparency, GPU frame time and exposure transitions.

## Board 2 — Geometric and retro media

![Four geometric/retro techniques: pixel art, voxel, low-poly, PS1-era retro 3D](../assets/art-styles/board-02.png)

Quadrants: pixel art, voxel, low-poly, PS1-era retro 3D.

### Pixel art — deliberately authored pixels

- **Signature:** crisp stepped outlines, intentional pixel clusters, controlled limited palette and one consistent pixel scale. Details such as single-pixel specular highlights, selective outlines, tiled patterns and silhouette-first animation carry the visual information. Dithering and hue shifts can represent gradients without smoothing the image.
- **Build:** use a pixel editor such as Aseprite or Krita, tile maps, sprite sheets, animations and a consistent base viewport/pixels-per-unit. Use nearest-neighbor filtering and integer-scale presentation where the project expects even pixels; Unity URP Pixel Perfect Camera and Godot's relevant viewport/integer stretch settings are examples. Orthographic 2D naturally supports the medium; 3D scenes can incorporate pixel textures if intentionally designed.
- **Glossary:** pixel cluster is a cohesive group of pixels; dithering alternates colors; sprite sheet/atlas packs frames or images; nearest-neighbor samples without blending. Avoid mixed pixel grids, blurry filtering and uncontrolled subpixel shimmer. Verify legibility/animation at native size, scrolling, zoom and varied aspect ratios.

### Voxel — volumetric block construction

- **Signature:** three-dimensional cells arranged on a spatial grid, stepped rock and foliage silhouettes, square-pattern materials, chunky detailed objects assembled from discrete volumes. Shading and color per face/cell produce readable blocks. Choose coherent voxel size and restrained light direction rather than mixing arbitrary-scale chunky props.
- **Build:** use voxel-authoring tools such as MagicaVoxel or an engine's actual voxel terrain pipeline; export or generate optimized mesh surfaces where appropriate. For dynamic worlds partition geometry into chunks and avoid drawing invisible interior faces. Use ambient occlusion or vertex shading to establish readable cell depth. Orthographic diorama or perspective exploration both work.
- **Glossary:** voxel is a sample/cell in a 3D grid; chunk is a grouped region of cells; greedy meshing merges compatible adjacent faces; palette index references a shared color set. A blocky mesh need not store voxels. Avoid one rendered object per cell at scale. Test chunk seams, collisions, destructible updates if desired, memory, object count and frame time.

### Low-poly — intentional simplified geometry

- **Signature:** strong silhouette, large clean planes, deliberately limited vertices and topology, faceted cliffs or cloth, compact geometric vegetation and props. Palette can be vibrant or muted; broad matte material regions and soft directional light emphasize form. Surface shading may be flat or selectively smooth.
- **Build:** simplify authored meshes deliberately in Blender or the native workflow. Use low-detail modular models, a palette texture or vertex colors, efficient UVs and material reuse. Maintain meaningful collision shapes. Use orthographic to emphasize graphic composition or perspective for depth and scale.
- **Glossary:** polygon/triangle count describes geometry; flat shading gives faces distinct normals; smooth shading blends them; topology describes mesh connectivity. Low-poly is neither voxel nor necessarily retro. Avoid random decimation that damages silhouette, broken normals or too many tiny material variations. Inspect geometry from gameplay distance, UV/material consistency, LODs, draw calls and collisions.

### PS1-era retro 3D — constrained early-console-inspired presentation

- **Signature:** very coarse geometry, limited textures and visible texels, blocky silhouettes, compact texture atlases, distant fog, sparse or stylized lighting and deliberate artifacts such as affine-looking texture warping, vertex jitter, dithering or limited internal resolution. Restricted scene palettes or color depth reinforce a chosen period-inspired look.
- **Build:** create low-resolution textures and mesh kits in Blender; apply nearest sampling and an intentionally low-resolution render output. On engines supporting custom shaders/post-process, emulate selected texture interpolation, vertex snapping or color quantization effects. Use a fixed or perspective camera with readable distance and fog settings; keep text/UI suitably crisp separately if needed.
- **Glossary:** affine mapping is screen-space texture interpolation; perspective-correct interpolation accounts for depth; vertex snapping maps positions to discrete increments; dithering approximates colors through patterns. These are optional visual choices, not a requirement for every early-console aesthetic. Avoid excessive warping, motion discomfort and unnecessary simulation of hardware flaws. Verify movement, text contrast and target frame times.

## Board 3 — 3D rendering and texture styles

![Four 3D rendering styles: photorealistic PBR, stylized 3D, hand-painted fantasy, cel-shaded/toon](../assets/art-styles/board-03.png)

Quadrants: photorealistic PBR, stylized 3D, hand-painted fantasy, cel-shaded/toon.

### Photorealistic PBR — physically plausible surfaces and light

- **Signature:** credible real-world scale, material and edge detail, varying roughness, directional microtexture, natural light and realistic shadows; believable wear follows actual surfaces and contact. Usually restrained scene color and exposure tied to materials and light sources rather than independent saturated tint everywhere.
- **Build:** use reference photos, Blender/Maya or existing authored meshes, UVs and physically based texture maps from compatible tools. Calibrate base color, metallic and roughness values; normal maps add apparent small detail; use appropriate reflection/GI/shadow support, tone mapping and exposure for the actual engine and target. A well-chosen perspective camera conveys scale and natural depth.
- **Glossary:** PBR means physically based rendering; albedo/base color covers surface color; metallic differentiates metallic and dielectric behavior; roughness shapes highlight spread; normal map changes lighting normals; GI is indirect light transport. PBR alone does not ensure photorealism. Compare dry/wet or bright/dark contexts, texture scale, geometry silhouette, lighting stability, GPU frame time and memory.

### Stylized 3D — exaggerated, coherent three-dimensional forms

- **Signature:** deliberately designed proportions, memorable shapes, larger curves or simplified angular planes, clean edge highlights, readable silhouette and controlled palettes. Surfaces may look plastic, paint, stone or fabric but use simplified roughness and texture shapes rather than photographic noise. Composed soft lighting often separates forms and creates depth.
- **Build:** establish a shape language (rounded, broad, tapered, angular) and palette before modeling, use reusable meshes and bevels, purposeful smooth normals, minimal gradients or art-directed material variation. Sketch silhouette, shade in Blender and test exact engine lighting. Use perspective or orthographic chosen for gameplay.
- **Glossary:** shape language is the repeated use of forms to signal character and identity; visual hierarchy guides attention; bevel rounds an edge; shading normal controls surface lighting. Stylized 3D can use PBR or non-photorealistic shaders. Avoid inconsistent proportions, generic gloss and assets from competing visual systems. Inspect distant readability, consistency, frame cost and rig/animation behavior.

### Hand-painted fantasy — authored illustration on 3D assets

- **Signature:** consciously painted surface gradients, visible brush accents and edge highlights, sweeping carved silhouettes, moss, worn stone, decorative wood and exaggerated metal trim. Use jewel colors, rich natural tones, warm/cool shadow shifts and purposeful accents with larger material regions. Fine painted texture is legible from the camera rather than uniform realistic noise.
- **Build:** sketch and author original meshes and UVs, paint textures in Blender/Krita/Substance or suitable software, set controlled shading and optional baked light/ambient cues. Avoid baking strong directional shadows into base color if expecting dynamic relighting. A perspective or isometric camera permits explicit placement of painted detail and material accents.
- **Glossary:** texture painting applies authored marks to a UV-mapped surface; texel density is texture resolution per unit of scene; baked ambient occlusion stores approximate contact darkening. Verify seam hiding, texel scale, color/lighting consistency, lights and shadows across expected states, texture budget and camera readability. Avoid harsh photo-detail overlays that clash with authored forms.

### Cel-shaded / toon — graphic bands and optional outlines

- **Signature:** shadow regions separated by intentional tonal steps, bright highlight shapes, flat color blocks, optional dark contour lines, expressive silhouettes and graphic effects. A warm/cool two- or three-band palette can make form legible with minimal shading detail. Toon rendering can depict many different character and world aesthetics.
- **Build:** configure material/light ramps or native toon diffuse support where available, and optional inverted-hull, screen-space or mesh-based outlines. Godot's StandardMaterial3D offers toon diffuse choices, Blender Freestyle can render lines in authored assets, and shader-capable engines can implement stepped lighting. Roblox may require approximation through supported geometry/materials and lighting rather than arbitrary custom 3D shader implementation. Use gameplay camera tests for consistent line visibility.
- **Glossary:** cel shading quantizes lighting into bands; ramp maps light intensity to designed color; NPR means non-photorealistic rendering; outline methods detect or generate edges. Avoid outlines flooding tiny distant objects or disappearing inconsistently, uncontrolled shadow-band jitter and excessive post effects. Verify banding during animation, anti-aliasing, silhouette and screen-space cost.

## Board 4 — Illustration and crafted media

![Four illustrative techniques: painterly 2D, anime-inspired, vector/flat, clay/handcrafted stop-motion](../assets/art-styles/board-04.png)

Quadrants: painterly 2D, anime-inspired, vector/flat, clay/handcrafted stop-motion.

### Painterly 2D — expressive color and brushwork

- **Signature:** visibly authored strokes, textured color masses, soft and hard edges, atmospheric color separation and detailed foreground/focal accents. Forms may be impressionistic or detailed, but coherent values establish clear depth. Painted lighting and layered silhouettes give a crafted illustration effect.
- **Build:** author layered backgrounds, sprites, foreground occluder layers and effects in a painting tool. Use parallax or multi-plane depth, transparent sprites and animation atlases; keep interactable object edges clear. Optional native 2D lighting can modify the look if the assets support it; avoid double lighting baked artwork. Use side-scrolling or other suited framing.
- **Glossary:** value is relative lightness; edge control differentiates focal detail from atmosphere; parallax layers move at different rates; sprite is an image used as a game object. Test clipping, seamless scroll/tile transitions, asset resolution, transparency overdraw, animation and silhouette legibility. Avoid excessive high-frequency texture across interactables.

### Anime-inspired — graphic illustrative character and world language

- **Signature:** intentional character proportions and expression, graphic facial/hair shapes, clean contour lines, broad color separation and distinct shadow/highlight shapes. Scenes can use richly painted backgrounds, selective speed lines and dynamic effects, but proportions and level of detail stay consistent. A varied palette supports mood and character identity.
- **Build:** create original character turnarounds and expression sheets, line and fill layers, separate sprites or rigged 3D models. Use frame-by-frame animation or rigs, stylized materials or cel lighting when useful, and effects consistent with the world. Match camera and framing to gameplay, e.g. side view for silhouette or third person for action.
- **Glossary:** turnaround shows multiple character angles; key pose defines an important motion stage; inbetween connects stages; cel shading is one compatible rendering method. Avoid treating anime as a single art style or copying recognizable characters, costume designs or frames. Verify face/pose coherence under camera changes, readability, animation timing, outline behavior and sprite/rig budget.

### Vector / flat — graphical shapes and colors

- **Signature:** simple crisp geometric or organic forms, clear vector-like silhouettes, controlled line weights, broad color fills, few intentional gradients and strong negative space. Depth is communicated through layering, overlap, scale and color hierarchy more than detailed physical material simulation. Iconography and type can help orientation.
- **Build:** author original shapes with SVG/vector editing software such as Inkscape. Import as vectors where the engine supports that workflow, rasterize at intended sizes if required, or tessellate to geometry. Use 2D scene layers, sparse shadow accents and consistent animation easing. A flat or orthographic camera makes presentation direct.
- **Glossary:** Bézier curve is a vector path; stroke is a path outline; fill is the enclosed region's color; tessellation converts shapes into polygons. Vector media can be richly detailed; flatness is a design choice. Check icon recognition, scalable curves, text contrast, rasterization at target sizes and fills/seams. Avoid excessive decorative shape noise or invisible interactable states.

### Clay / handcrafted stop-motion — tactile miniature construction

- **Signature:** hand-shaped volumes with slight asymmetry, matte or waxy clay highlights, visible fingerprints, brush marks or soft seams, fabric/paper/wood textures. Soft studio-like illumination, small set shadows, pastel or earthy coordinated palettes and an implied miniature scale. Deliberately stepped character motion may suggest photographed stop-motion.
- **Build:** sculpt or model original miniatures in Blender, use selective roughness and surface relief, soften edges and include subtle hand-made imperfections. Use pose-to-pose stepped animation or frame-by-frame sprites, with camera motion and UI remaining as responsive as the interaction requires. A close perspective or orthographic diorama makes texture and construction readable.
- **Glossary:** stop-motion animates discrete poses captured at intervals; stepped interpolation holds poses; squash-and-stretch exaggerates motion; subsurface scattering represents light within a material. Avoid uniform fingerprints, plastic shine or reducing input rate to mimic animation cadence. Profile sculpted geometry/texture budget and test gameplay controls independently of animation styling.

## Board 5 — Genre and mood directions

![Four mood-oriented aesthetics: gothic dark fantasy, post-apocalyptic, noir/monochrome, cozy storybook](../assets/art-styles/board-05.png)

Quadrants: gothic dark fantasy, post-apocalyptic, noir/monochrome, cozy storybook.

### Gothic dark fantasy — monumental, mysterious, decayed grandeur

- **Signature:** pointed arches, vaulted ceilings, spires, tattered textiles, carved stone, elaborate metalwork, stained glass and candlelit ruins. Tall pointed silhouettes and heavy foreground masses emphasize ominous scale; muted indigo, charcoal, cold stone and sparse warm gold/crimson guide attention. Deep directional shadows and contrasting shafts of light define space.
- **Build:** modular architectural motifs, original ornament and props, selective surface distress, limited translucent mist and shadows in supported render quality. Compose a low perspective to emphasize height or isometric to emphasize traversal readability; use color and value pathways toward interactables.
- **Glossary:** chiaroscuro emphasizes light/dark contrast; silhouette framing shapes the atmosphere; Gothic-inspired tracery is geometric ornamental window/stone structure. Avoid making all areas uniformly dim, obstructive atmospheric effects or indiscriminate decorative repetition. Test enemy/route readability, color-independent cues, camera clearance, shadow/volumetric budgets and display brightness variation.

### Post-apocalyptic — damaged environments and adaptation

- **Signature:** broken urban/industrial structures, cracked masonry, damaged signage, faded paint, improvised repairs, scavenged objects and ecological regrowth where appropriate. Use irregular broken silhouettes, rust/earth/green backgrounds with small practical color accents. Dusty directional light and contrasting protected shelters create environmental narratives.
- **Build:** vary modular damage and intact structure; use decal/trim sheets, shared wear textures, debris kits, credible collapse patterns and visible routes. Instance repeated debris/vegetation and choose lower detail away from players. Perspective exploration, panoramic or isometric views suit distinct experiences.
- **Glossary:** weathering represents temporal exposure; material wear mask isolates affected regions; debris kit is a reusable broken asset set; environmental storytelling communicates events through scenery. Avoid uniform dirt, arbitrary damage, dense collision clutter and visual redundancy. Verify traversal and important interactions, collision proxies, landscape consistency, asset density and performance in heavy scenes.

### Noir / monochrome — value-first visual narrative

- **Signature:** desaturated or grayscale palette, deep dark masses, hard-edged or carefully softened spotlight shadows, wet surfaces, interior pools of light, graphic silhouettes and controlled negative space. One isolated accent color can signal a meaningful object. Strong separation between subjects and background creates cinematic drama.
- **Build:** establish a value chart before texturing, selective light and material contrast, local shadow shapes, tone mapping or controlled post grade. Compose dramatic perspective or fixed-camera framing while preserving spatial information; use effects such as directional shadow patterns only when the game engine supports them at acceptable cost.
- **Glossary:** monochrome uses one hue/value range; low-key lighting concentrates light in dark scenes; chiaroscuro contrasts darkness with highlights; color grading changes the image's overall color response. Avoid simply desaturating a busy scene, crushing blacks or losing UI contrast. Check route readability and accessible indicators without hue dependence, screen brightness and shadow cost.

### Cozy storybook — inviting and readable handcrafted warmth

- **Signature:** rounded forms, gentle asymmetry, charming oversized details, warm wood, soft woven textures, foliage, illustrated signposts and small everyday objects. Use muted pastel or earthy warm palettes with botanical accents, diffuse daylight and soft shadow hierarchy. Clear welcoming landmarks and uncluttered compositions reinforce a pleasant experience.
- **Build:** establish repeatable proportions and shared art motifs, use hand-painted textures/sprites or softly stylized 3D materials, gentle animation and controlled particles. Use orthographic diorama or close third-person perspective to support expressive props and social spaces; communicate interactive affordances with recognizable shapes.
- **Glossary:** storybook illustration uses designed narrative shapes, compositions and color; visual warmth refers to perceived atmosphere rather than one mandatory hue; ambient animation gives subtle noninteractive motion. Avoid infantilizing every feature, oversaturating colors, cluttering with decorative props or excessively slow interaction. Verify expressive detail near and far, serene readability, controls and low-device performance.

## Common graphical building blocks

These are techniques found in professional graphics pipelines. Choose the combination that supports the target style, engine, player distance and device budget. Look for actual engine support before promising an effect.

| Graphics category | Technical vocabulary and purpose |
|---|---|
| Shape and geometry | Mesh, vertices, triangles, topology, bevel, silhouette, smooth or flat normals, modular kit, instancing, collision proxy. Shapes establish readable identity long before texture detail. |
| Surface material | Base color/albedo, metallic, roughness, normal, height/displacement, ambient occlusion (AO) map, opacity/alpha and emission maps. Physically based rendering (PBR) describes material interactions; stylized or non-photorealistic rendering (NPR) deliberately changes how form and light read. |
| Texture and sprite craft | UV mapping, texture/sprite atlas, trim sheet, texel density, palette, pixel cluster, dithering, nearest-neighbor and linear filtering, mipmaps, anisotropic filtering. Use appropriate resolution and sampling; test the scene in motion. |
| Lighting and atmosphere | Direct light, global illumination (GI)/indirect light, ambient occlusion, color bleed, baked lightmap, real-time shadow, shadow softness, reflection probe, screen-space reflections (SSR), HDR image-based lighting (IBL), fog and volumetric light. Choose supported approximations when a renderer lacks a feature. |
| Post-processing and camera | Color grading, exposure, tone mapping, bloom, depth of field, vignette, film grain, motion blur, anti-aliasing, render scale, field of view, parallax and atmospheric perspective. Preserve gameplay clarity and accessibility. |
| Animation and FX | Keyframes, animation rig, skinning, IK, animation blend, easing, flipbook, particle emitter, decals, shader effects, VFX lifetime, frame pacing and state feedback. Verify animation at gameplay speed and camera framing. |
| Asset scale and performance | Level of detail (LOD), culling, draw calls, batching, instancing, texture streaming, overdraw, triangle count, memory, CPU/GPU frame time. Profile the actual game and target devices; use visual cues rather than needless detail. |

## Camera, projection and layering modifiers

Add the requested camera/representation independently of the aesthetic. Confirm whether the user wants a visual appearance, a camera change, or a change to the actual movement and game rules.

| Modifier | Meaning and implementation clues | What to verify |
|---|---|---|
| Orthographic | Parallel projection; objects retain screen scale with depth. Suitable for UI-clear dioramas, tile-based worlds or architectural views. | Correct zoom, screen framing, occlusion and click/touch targets. |
| Isometric / dimetric | Angled parallel projection or matching 2D tile art. True isometric has equal axial foreshortening; classic 2:1 pixel tiles commonly use a dimetric approximation. | Tile seams, elevation, depth ordering, selection geometry and grid movement. |
| Top-down | Vertical or angled overhead camera; can be orthographic or perspective. | Readability of routes, characters, shadows and interactables. |
| Side-scrolling | Side view with horizontal or vertical traversal. Add layered/parallax scenery where relevant. | Collision and movement plane, camera bounds, scrolling and visible obstacles. |
| 2.5D | Context-dependent term: 2D motion in a rendered 3D scene, layered imagery with depth, or 2D-looking presentation of 3D content. | Movement and collision plane, layer sorting, camera constraints and depth effects. |
| First person / third person | The player sees from a character viewpoint or observes the character in scene. | Field of view, camera collision, occlusion, motion comfort, character scale and aiming. |
| Cinematic / fixed camera | Deliberate shot composition, lens/FOV, camera staging, depth of field, cuts and lighting. | Maintain navigation, feedback, input and motion comfort in actual gameplay; use effects purposefully. |

## Turn a visual style into working art direction

- Select relevant visual axes, read the matching style section and inspect current visual and engine evidence. Formulate a compact palette, shape and material vocabulary, lighting plan, asset constraints and camera direction. A hybrid style needs a deliberate common vocabulary across its parts.
- Make or refine a representative small scene or asset set suited to the project. Compare at the player's actual viewing distance and camera motion, including interactions. Preserve art the user has accepted unless the brief asks to replace it.
- Choose the asset pipeline that works for the engine: sprite sheets/atlases and native 2D, meshes with appropriate import formats/material maps, procedural geometry or a level/terrain editor. Use the project's available game-visuals, engine and image/asset skills as appropriate. For generated art, treat boards as references; produce original game-ready assets with suitable size, transparency, topology, rights and performance.
- Keep lighting, camera, shaders, device capabilities and content scale aligned. Measure frame pacing, memory, draw calls, overdraw and loading as relevant on representative device/settings. Different rendering paths support different effects. If an engine cannot reproduce one technique, choose a supported alternative that captures the intended look and explain meaningful limits of verification.

### Implementation references

- [Roblox artist onboarding](https://create.roblox.com/docs/onboarding/artists), [Roblox PBR textures and filtering](https://create.roblox.com/docs/art/modeling/surface-appearance), [Roblox lighting](https://create.roblox.com/docs/environment/lighting), [Roblox MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler).
- [Unity 2D Pixel Perfect Camera](https://docs.unity.com/en-us/engine/6000.7/manual/unity2d/2d-urp/2d-pixelperfect/prep-sprites), [Unity Profiler](https://docs.unity3d.com/Manual/Profiler.html); select the actual project's Unity version and render pipeline.
- [Unreal material inputs](https://dev.epicgames.com/documentation/en-us/unreal-engine/material-inputs-in-unreal-engine), [Lumen GI and reflections](https://dev.epicgames.com/documentation/en-us/unreal-engine/lumen-global-illumination-and-reflections-in-unreal-engine), [Unreal rendering feature support](https://dev.epicgames.com/documentation/en-us/unreal-engine/rendering-features-reference), [Unreal orthographic camera](https://dev.epicgames.com/documentation/en-us/unreal-engine/orthographic-camera-in-unreal-engine), [Unreal Insights](https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-insights-in-unreal-engine).
- [Godot resolution and pixel art settings](https://docs.godotengine.org/en/stable/tutorials/rendering/multiple_resolutions.html), [Godot 3D materials](https://docs.godotengine.org/en/stable/tutorials/3d/standard_material_3d.html), [Godot camera projection](https://docs.godotengine.org/en/stable/classes/class_camera3d.html), [Godot 2D sprite animation](https://docs.godotengine.org/en/stable/tutorials/2d/2d_sprite_animation.html), [Godot 2D lights and shadows](https://docs.godotengine.org/en/stable/tutorials/2d/2d_lights_and_shadows.html).
- [Blender Principled BSDF material guide](https://docs.blender.org/manual/en/latest/render/shader_nodes/shader/principled.html), [Blender Freestyle line rendering](https://docs.blender.org/manual/en/5.0/render/freestyle/introduction.html).
