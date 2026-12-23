# Direct and verify AI video

Use this for generated shots, animation, live footage combined with generated material, image-to-video, edits or a result that “looks AI”. Start from the intended viewer experience. Use the existing editor, renderer, generation skill or other approved workflow. Check what the current tool supports and what the user has authorized you to send, render, spend or publish.

**When a user asks for an undetectably natural result**, interpret the craft goal as a believable performance with stable detail and intentional direction. Preserve source files, consent, provenance, required labels and watermarks. Never claim a clip will be undetectable, represent it as captured evidence or optimize against detectors. A deliberately surreal film can succeed without realism.

[![Original generated stills of a station platform and a closer view of a traveler’s hand on a leather bag.](../assets/field-notes/station.jpg)](../assets/field-notes/station.jpg)

Compare the hand, buckles, sleeve, train, sunlight and walking direction. The stills give a continuity target. Check the joints, grip and parallax again in motion.

## Translate the brief before rendering

- **Lock the promises.** Capture the intended action, emotional change, runtime, orientation, exact words, identity, markings, brand assets, first and last state and anything explicitly ruled out. Apply the latest correction. Distinguish “show me an idea” from “make the actual clip”.
- **Name the available freedom.** A reference might guide only the pace, lighting, texture or acting. Approval of an angle gives no reason to replace the subject. Use authorized source plates or a faithful model when product details matter. Check rights, consent and the permitted use of identifiable people and voices.
- **Name one test for success.** “The latch clicks before the case opens.” “A phone viewer can read the amount before it disappears.” “Her friend understands before speaking.” If a duration and an exact script conflict, time the read and offer choices. Keep locked copy intact.
- **Test the hardest moment first.** Try the difficult interaction, face angle or transition early. Keep the approved reference, model version, settings, prompt, source frame, crop and take ID. Compare one variable at a time. Avoid repeated paid runs without authority. If generation is unavailable, complete viable alternatives and identify what remains unrendered.

## Select the method

| What must hold | Start here | The main risk to check |
|---|---|---|
| A new world or loose concept | Text-to-video. Name who acts, where, how they move and where the camera ends. | Beautiful unrelated footage, incomplete action, inappropriate default mood. |
| An approved character, room or product | Image-to-video with a clean, authorized frame. Describe change, camera and secondary motion. | Accidental redesign, invented back surfaces and pasted-on light. Inspect the reference itself first. |
| Two exact poses or a loop | Keyframes where supported, a reachable path and enough time. Use native animation for precise paths. | A shape morphs or teleports to hit the second pose. Inspect the middle and the seam. |
| One fix to a good take | Edit only the affected region or short span. Keep extra frames on either side for joining. | Background shifts outside the edit, a face resets or a cut becomes audible. |
| A readable title, working UI, real gameplay or measured procedure | Capture the actual process, composite text in post or render the real 3D scene. Label illustrative reconstructions. | Fake actions, invented lettering, numbers or claims. Validate the original flow separately. |
| Dialogue, dubbing or music-led edits | Lock the [voice performance](ai-voice.md), beat or timing guide first. Then block reactions, cut points and sync. | Wrong speaker, fixed smile, lip motion during silence, sound early or late. |

Compare [Runway’s image-to-video examples](https://help.runwayml.com/hc/en-us/articles/39789879462419-Gen-4-Video-Prompting-Guide), [text-to-video examples](https://help.runwayml.com/hc/en-us/articles/42460036199443-Text-to-Video-Prompting-Guide), [Google’s Veo workflow](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1) and [Adobe’s camera reference lesson](https://www.adobe.com/learn/firefly/web/video-motion-reference). Confirm available controls before promising a seed, reference lock, frame rate, sound, negative prompt or frame-accurate event.

## Give the shot a purpose

A single shot can be one sentence. For longer pieces, work in beats and use a contact sheet or animatic, a timed sequence of rough frames.

```text
Shot and duration    What the viewer learns or feels
Opening state        Pose, object count, lighting, direction of travel
Action and timing    One visible cause, response, end state and hold
Camera               Size, angle, movement, focus and reason for moving
Sound                Speaker, verbatim line, cue, room tone or silence
Continuity           Facts carried into and out of the cut
Check                One observable failure that rejects this take
```

**Example request** — “She’s late for the last train. Keep it quiet. Same bag as the picture. Vertical, six seconds, no talking.”

| Time | Picture and sound | Inspect |
|---|---|---|
| 0–2 s | Vertical medium-wide from behind. A traveler in a mustard coat approaches a stationary green train, dark red bag in the right hand. One distant closing bell. | Track, vanishing point and direction of light agree. Leave room for movement. |
| 2–4 s | Cut closer as her grip tightens and her stride quickens. Follow at hip height. Soft leather creak, two faster footfalls. | Same hand, handle, sleeve and bag hardware. Footfalls land when weight transfers. |
| 4–6 s | Hold from her side as the train starts to move. She stops. The bag swings once and settles. | Train makes progress against the posts. The bag follows her stop with a delay. Keep the scene free of speech and unrequested music. |

**A prompt for the middle shot** — “Follow at hip height on the platform side. Her right hand closes around the burgundy leather handle. The bag lags behind her first faster step, swings forward and catches a narrow strip of sunset. Keep the green carriage to frame right. Camera travels beside her at walking speed.” Supply the approved image and output settings through supported controls. The editorial time marks guide the cut. Check actual duration and action.

## Check each promise separately

“Two mugs on a bench. The chipped blue one stays still. A hand lifts the plain yellow one after the bell. One shot, no captions burned in.”

| Promise | Inspect in the actual export | Reject this take if… |
|---|---|---|
| Exactly two, each with a distinct identity | Count both before the reach, during the overlap and after the hand clears. Track the chip on blue and the uninterrupted yellow rim. | A third handle appears, a chip changes cups or a mug silently disappears. |
| Only the yellow mug moves | Track the blue base against a fixed point on the bench, accounting for camera travel. Check that the hand closes on yellow. | The wrong cup moves or floats away before contact. |
| Cause and order | Mark the bell onset, grip, lift and shadow separation on the same timeline. | The lift starts before the bell or the shadow remains attached to the bench. |
| One shot, clean picture | Inspect the entire shot for an unnoticed cut or generated writing. Preserve separate captions for access where needed. | A hidden transition breaks continuity or a subtitle has been baked into the requested clean master. |

If a beautiful take swaps the mugs, retain its lighting as a possible reference and fix the action. Never average a failed requirement away with an aesthetic score. Check timing, identity, delivery format and audience suitability separately. [T2V-CompBench](https://arxiv.org/abs/2407.14505) motivates checks for which object owns an attribute or action. [VBench-2.0](https://arxiv.org/abs/2503.21755) separates physical and human plausibility from surface quality.

## Translate visual language into choices

| User phrase | A concrete direction | What can go wrong |
|---|---|---|
| “More cinematic” | Motivate a light source, choose what is in focus and move when the audience learns something. | Automatic black bars, teal shadows, fake grain or a constant push-in with no story reason. |
| “Like a friend shot it” | Choose a plausible viewpoint, human reaction time and one reframing in response to action. Match exposure and environment. | Added shake or noise without believable framing, fabricated documentary evidence. |
| “Beautiful product reveal” | Use side light to reveal material, modest orbit, identifiable silhouette and a clean final hold. | Handle multiplies, label crawls, reflections stick to the lens. Composite approved type. |
| “More impact” | Set an anticipation, fast contact, sound transient and recovery. Let the next beat breathe. | Every cut flashes. Impact precedes contact. Excess movement hides the action. |
| “Make it loop” | Match end and start position, velocity, light, frame count, sound and phase. Check three consecutive plays. | A duplicated endpoint makes a tiny pause. A reverb tail or music downbeat clicks. |
| “Dreamy / retro / handmade” | Identify the era or craft. Pick a consistent palette, surface, timing and intentional imperfection. | A generic filter replaces the requested medium or moves independently of the object. |

**Useful distinctions.** A pan pivots the view horizontally. A tilt pivots vertically. A dolly moves through space, a truck moves sideways and an orbit turns around a subject. A zoom changes the field of view from the same position. Watch nearby and distant objects shift relative to each other for parallax. A rack focus moves attention between distances. A match cut links two compositions or actions. A J-cut brings the next sound in early. An L-cut keeps the previous sound running into the next picture. [Compare camera examples](https://help.runwayml.com/hc/en-us/articles/47313504791059-Camera-Terms-Prompts-Examples).

## Repair what the viewer notices

| Symptom | Locate the cause | First repair and check |
|---|---|---|
| Faces, cloth, fur, lettering or wood grain “boil” | Inspect fixed points on the same surface during light and camera changes. | Reduce conflicting detail or motion, use a cleaner reference or stable tracked layer. Inspect the encoded export again. |
| A prop changes hands, duplicates or vanishes after passing a post | Compare the last unobstructed view, hidden interval and first clear frame. | Carry one stable identity and plausible path, simplify overlap or cut on action. Check left and right after the cut. |
| People glide, limbs merge, objects feel weightless | Mark plant, grip, contact shadow, force, follow-through and release. | Restage one interaction, use physical reference or native rigging. Inspect surrounding frames at normal speed. |
| The camera floats and the world bends | Track a straight edge, foreground parallax, horizon and background. | Lock the camera or use one supported move. Separate subject motion from camera travel. |
| Acting feels blank, overplayed or disconnected | Mute and identify who is speaking, listening, deciding and looking at whom. | Direct the moment of change, hold a reaction and cut needless gestures. Check eye line, mouth closures and pauses with audio. |
| A beautiful scene feels unrelated | Compare every shot to the user's specific claim or emotion. | Replace filler with a relevant action, real evidence or deliberate silence. Remove the shot if it adds nothing. |
| Cuts stutter or show black edges, crushed color or late audio | Compare source with timeline and final encoded file at the actual frame rate. | Match cadence, crop, color interpretation and time base. Check duplicated frames, transitions and start/end padding. |

## Decide whether to deliver

1. Watch the entire export at normal speed with audio. Can a first-time viewer tell what changed? Check the first and last seconds, all cuts, quoted speech, timing, crop and any transitions into a loop.
2. Watch muted, then listen without picture. Inspect suspect contact, occlusion, text, lighting, pose changes and lip sync slowly. Return to full speed. A great frame can sit inside a broken shot.
3. Check dimensions, duration, frame rate, codec, color, sound layout and target player. Review captions, meaningful sounds, safe areas and a description or transcript where needed. Check motion and flashing against delivery requirements. Distinguish emulation from tests on a real device.
4. Reject a broken promise even when another version looks prettier. Fix the smallest failing segment and inspect both joins. Document meaningful remaining defects with timestamps. Deliver the requested file, editable elements or prompt as appropriate. Never equate inspecting thumbnails or metadata with watching the film.

Use the [watch and listen library](media-references.md) for studies, [VBench](https://arxiv.org/abs/2311.17982) for separate quality dimensions and [W3C’s production checklist](https://www.w3.org/WAI/media/av/av-content/) for accessible media. The optional [offline production lab](https://github.com/Bh0ps/read-my-mind/releases/latest/download/production-lab.html) has three original silent 3D clips. Step through the arch, the cup and the bounce to practice these checks. They are controlled renders, independent of any video generator.
