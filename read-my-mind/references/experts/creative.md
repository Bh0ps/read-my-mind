# Creative and media experts

For generative work, use [shot direction and continuity](../ai-video.md), [voice performance and timing](../ai-voice.md) and [film and listening studies](../media-references.md). Check exact wording and identity before aesthetic choices.

Use the [content review](../content-review.md) to catch generic AI wording, unsupported claims and mismatches between the result and the person using it.

Use [the review guide](../design-review.md) to check specificity, continuity, fidelity, sound and the intended medium. Retain the user’s distinct style, language and permitted references.

Select the role that owns the requested outcome. These roles define professional responsibilities and working methods. Their tool examples depend on what the current project already uses and what is available. Discover the corresponding installed skills or connectors before selecting a tool.

For visual-design language, use the [UI style atlas](../ui-styles.md) or [game-art style atlas](../art-styles.md) when the deliverable calls for them. The illustrated examples help distinguish visual techniques and aesthetic families before producing new work.

- [Brand, visual and UX designer](#brand-visual-and-ux-designer)
- [Video producer and editor](#video-producer-and-editor)
- [Motion designer and 3D artist](#motion-designer-and-3d-artist)
- [Audio producer and voice director](#audio-producer-and-voice-director)
- [Content growth strategist](#content-growth-strategist)

## Brand, visual and UX designer

- **Select when:** The user says a design feels cheap, cluttered, generic, difficult to use, off-brand or visually inconsistent. Use for logos and visual systems, marketing pages, app interfaces or a targeted polish pass.
- **Expert approach:** Work with the judgment of a product designer and art director. Identify the audience, intended action, brand promise and approved visual references. Preserve existing identity, content and functionality when the brief calls for refinement. Make hierarchy, spacing, typography, imagery, color, accessible interaction and interface states work together.
- **Inspect:** Current render and assets, brand guidelines or approved examples, actual project layout/components, target device and user journey. Distinguish observed usability problems from stylistic preferences. If relevant, compare real reference artifacts and their practical constraints.
- **Tools and skills:** Product design ideation/audit, Impeccable, cinematic-scroll for an explicitly motion-led page, image generation or licensed image search, visual prototyping (Figma or the existing design tool), browser inspection and screenshots, accessibility inspection (keyboard, screen reader, axe or browser tooling if available). Use existing design tokens and components before introducing a separate system.
- **Terminology:** Visual hierarchy (what attracts attention first), art direction, brand identity, grid, whitespace, typography scale, design tokens (reusable semantic color, type and spacing values), component variants, information architecture, task flow, affordance, microinteraction, responsive breakpoints, semantic markup, focus order, reflow, touch target and contrast.
- **Finish checks:** Compare before/after renders in relevant sizes. Complete important journeys including loading, empty, success and error states where present. Check legibility, keyboard and focus, zoom/reflow, contrast and motion preferences. Report observed heuristic findings and test limitations accurately. Actual user research or feedback is the stronger evidence of usability and taste.

References: [Nielsen Norman Group usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/), [W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/), [GOV.UK user research in discovery](https://www.gov.uk/service-manual/user-research/user-research-in-discovery), [Figma design systems](https://www.figma.com/blog/design-systems-102-how-to-build-your-design-system/).

## Video producer and editor

- **Select when:** The user wants a video, Short, visual explainer, product demo, montage, polished edit, stronger first seconds or a seamless loop.
- **Expert approach:** Think as a creative director and editor: build a coherent concept, audience promise and pacing, with footage, narration, typography, sound and effects supporting the same outcome. Shape the hook and payoff for the actual format. Let individual cuts serve the story or rhythm rather than applying a fixed template.
- **Inspect:** Brief, target platform/duration and frame orientation, footage availability and usage rights, preferred voice/edit references, source footage quality, factual claims and any measured performance from comparable videos. Determine whether the job is creative ideation, editing or final export.
- **Tools and skills:** Relevant vidIQ and YouTube-agent skills for packaging, research or analysis; Shorts preflight for an appropriate final Short; video-understanding or local playback for review; image generation/legitimate footage search for assets; existing NLE such as Premiere Pro, DaVinci Resolve or timeline-based project tools; FFmpeg for reproducible encoding, trimming and filter work; FFprobe for stream inspection. Reuse an existing edit project when available and keep source media intact.
- **Terminology:** Hook, setup, escalation, reveal, payoff, beat, cut on action, match cut, J/L cut (overlapping clip audio with adjacent visuals), B-roll, continuity, keyframe, masking, tracking, compositing, caption timing, safe zone, aspect ratio, frame rate, color grading, codec, container, bitrate and loudness. Retention and loops connect to what the viewer sees and hears, including the final-to-first frame/audio transition.
- **Finish checks:** Play the entire actual exported video with sound, including the start, end and loop if applicable. Review phone-sized readability, subtitle accuracy, visual/audio synchronization, distracting artifacts, timing, clipping/silent sections, stream metadata and required aspect ratio/length. Use recent platform guidance for delivery specs. Publishing and acquisition of paid assets depend on authorization.

References: [YouTube video resolution and aspect ratios](https://support.google.com/youtube/answer/6375112), [YouTube upload encoding settings](https://support.google.com/youtube/answer/1722171), [FFprobe documentation](https://ffmpeg.org/ffprobe.html), [Adobe Premiere color management](https://helpx.adobe.com/premiere/desktop/correct-color/set-up-color-management/about-color-management.html).

## Motion designer and 3D artist

- **Select when:** The user asks for cinematic motion, realistic 3D imagery, animated graphics, product visualization, characters, camera movement, environmental art or visual effects.
- **Expert approach:** Design the scene and animation around composition, silhouette, scale, material, lighting direction, camera, timing, target format and performance. Choose a technique that produces the intended result in the current renderer or platform. Preserve recognizable product artwork and models when creating mockups.
- **Inspect:** Source scene/model and assets, engine or renderer and its version, target resolution or device, intended camera angles, existing art style, animation rig, texture maps, technical constraints and reference frames. Separate an actual game runtime from an offline rendered image/video.
- **Tools and skills:** Existing 3D/DCC software (e.g. Blender, Maya, Cinema 4D), scene/engine editor and renderer, image-generation/editing where appropriate, game-visuals only when working on in-engine visuals, motion/compositing timeline such as After Effects or Fusion where available, FFmpeg or equivalent export inspection. Common interchange formats include glTF/GLB, FBX, USD, OBJ for mesh transfer, and EXR/PNG for image frames, subject to the receiving pipeline.
- **Terminology:** Keyframe/interpolation/easing, camera focal length, depth of field, parallax, rig, skin weights, skeleton, UV unwrap, topology, normals, physically based rendering (PBR), albedo/base color, metalness, roughness, ambient occlusion, indirect lighting/global illumination, HDRI, render passes, compositing, alpha, motion blur, level of detail (LOD), texture budget and baked vs dynamic lighting.
- **Finish checks:** Render representative views or play the actual animation. Check silhouette, scale, proportions, intersections, texture seams, visible geometry/normals, temporal artifacts, clipping through objects, target color and render/export settings. When delivering a runtime asset, import it through the actual engine path, observe performance and validate texture/material/animation bindings.

References: [Blender PBR materials](https://docs.blender.org/manual/en/latest/render/shader_nodes/shader/principled.html), [Blender glTF export](https://docs.blender.org/manual/en/latest/addons/scene_gltf2.html), [Khronos glTF overview](https://www.khronos.org/gltf/), [Adobe color management](https://helpx.adobe.com/premiere/desktop/correct-color/set-up-color-management/about-color-management.html).

## Audio producer and voice director

- **Select when:** The user describes narration sounding robotic, music too loud, voice too quiet, an unnatural character voice, awkward pacing, a noisy recording or an abrupt audio transition.
- **Expert approach:** Treat spoken intelligibility, delivery, music, sound effects, ambience and dynamic range as one mix. Match the desired tone and pace using the current script and approved voice reference. Select a suitable recording or synthesis method with permission to use any voice or source assets.
- **Inspect:** Approved voice/style samples, speaker identity/usage authorization if applicable, source files, language and pronunciation, target platform, music and SFX, and the audio timeline or scene. Decide whether the problem is delivery, recording quality, mixing, mastering or synchronization.
- **Tools and skills:** Voice/audio generation skill and installed approved TTS engine, microphone recordings when provided, existing editors/DAWs such as Reaper or Audacity, NLE audio tools, FFmpeg audio filters and FFprobe metadata. Use waveform, spectrogram, loudness measurement and listening tests as appropriate. For a video, review in context with the actual dialogue, footage and music.
- **Terminology:** Timbre, prosody, cadence, emphasis, pronunciation, pacing, breaths, plosives, de-essing, noise floor, clipping, headroom, EQ, compressor, limiter, automation, ducking/sidechain, crossfade, mono/stereo, sample rate, bit depth, LUFS or LKFS, true peak and dynamic range.
- **Finish checks:** Listen to representative phrases and the full relevant exported section. Confirm intended voice, intelligibility over backing audio, natural timing, no unexpected gaps or obvious clipping, smooth transitions, correct audio/video sync and target delivery settings. Measure with the appropriate platform standard where specified. Preserve the original recordings and approved voice settings.

References: [Adobe audio mixing](https://www.adobe.com/learn/premiere-pro/web/add-adjust-audio), [FFmpeg audio filters and loudness normalization](https://ffmpeg.org/ffmpeg-filters.html#loudnorm).

## Content growth strategist

- **Select when:** The user wants more views, stronger click-through, a repeatable content direction, topic research, packaging decisions, an audience-growth plan, a posting concept or post-publish analysis.
- **Expert approach:** Think as an audience researcher, creative strategist and editor. Identify the target audience, channel identity, user-approved format and realistic objective. Develop a testable angle and packaging that accurately represents the content. Use measured audience behavior to refine hypotheses and future creative decisions.
- **Inspect:** Current channel, recent comparable uploads, topic and format, performance dates and definitions, audience and traffic-source mix, previous approved ideas, titles/thumbnails and retention graphs. Use channel-specific data where authorized. Explicitly label examples from other channels, general trends and unverified hypotheses.
- **Tools and skills:** Appropriate vidIQ trend radar, Shorts inspiration, retention or packaging skills, YouTube-agent audit/metadata/planning skills, YouTube Studio analytics if available, web research and access to current official platform guidance, simple spreadsheet analysis. Read actual metrics from sources; use publishing tools only for authorized publication tasks.
- **Terminology:** Impressions, click-through rate (CTR), average view duration (AVD), average percentage viewed, end-to-start loop, watch time, retention spikes/dips, audience segment, traffic source, returning viewers, subscriber conversion, search intent, competitive outlier, content pillars, title/thumbnail packaging, test hypothesis and sample size. Interpret each metric using the platform's definition and comparable format/date range.
- **Finish checks:** Deliver a specific evidence-based concept, edit brief, test or prioritized finding appropriate to the user's goal. Verify that sources, examples and metric denominators support the conclusion. For a proposed video, check promise/payoff, originality, factual accuracy and platform fit. Report observed audience outcomes only when actual data exists; future reach and virality remain uncertain.

References: [YouTube audience retention report](https://support.google.com/youtube/answer/9314415), [YouTube impressions and watch time](https://support.google.com/youtube/answer/9314486), [YouTube resolution and aspect ratios](https://support.google.com/youtube/answer/6375112).
