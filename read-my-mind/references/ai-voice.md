# Direct and verify AI voice

Start with who is speaking, who is listening, what just happened and what the listener should understand or feel. The job might be a calm tutorial, a line of dialogue, an audiobook pickup, a screen-reader prompt or a warning the player hears fifty times. A beautiful generic narrator can fail any of them.

A request for “human”, “less AI” or “undetectable” calls for natural phrasing, faithful words and an appropriate performance. Keep required disclosure, consent, provenance and watermarks. Never claim a synthetic recording is human or undetectable. Never use a person's recording as permission to clone, impersonate or imply their endorsement. Choose an authorized voice, or translate the reference into broad qualities such as intimacy, pace and resonance. Protect private scripts and recordings.

[![Generated study of a recording booth, pop filter, headphones and mixing console.](../assets/field-notes/sound.jpg)](../assets/field-notes/sound.jpg)

Judge the isolated voice and the final mix. The picture illustrates the listening setup. The optional [production lab](https://github.com/Bh0ps/read-my-mind/releases/latest/download/production-lab.html) contains six actual synthetic voice samples, with scripts and notes.

## Protect the request

1. **Find the approved source.** Identify script version, language and locale, pronunciation notes, voice ID or approved preset, intended listener, timing window, mix and output format. Recover the actual accepted take when possible. “I like that one” applies to the specific version and aspect the user liked. Keep voice choices local to that project unless instructed otherwise.
2. **Distinguish verbatim from editable.** Keep promised dialogue, names, figures, units, negations, quoted material and required wording intact. Maintain a display script and a separate synthesis copy for pronunciation if needed. Record any approved changes. Never silently shorten or “improve” locked text to make it fit.
3. **Choose an available path.** Inspect the current voice skill, supported languages, stock voices, local models, limits, usage rights and actual cost. Prefer the already approved voice and pipeline. A link to a demo supplies listening context only. Avoid sharing sensitive text or audio with new providers without authority.
4. **Audition the difficult bit first.** Include a name or number, a shift in attitude, a pause and the next line. If the user already picked a voice, keep it and vary only the delivery. Compare takes in similar conditions at matched perceived loudness. Change one variable, retain the original and choose against the intended effect. Spend no unapproved credits.
5. **Lock the choice.** Record model and revision, voice ID or mix, language, supported style controls, speed, seed if supported, exact synthesis copy, pronunciations, segment boundaries and chosen file. Preserve the accepted audio. Settings cannot guarantee identical regeneration.

## Direct a performance, one listener at a time

**Example request** — “Same words. Sound like you just spotted the last train, talking to a friend, no announcer voice.”

```text
Spoken text       The last train leaves in five minutes. We can still make it if we run.
Listener          A friend standing next to you on the platform
First thought     You have just seen the departure board. Let “five” carry the surprise.
Turn              After a quick pause you have a plan. Give “still” the lift.
Keep              Approved voice and accent, exact words, audible final consonants
Reject            Sales pitch, two identical sentence endings, added gasp or music
```

Send direction separately from spoken words when supported. On plain TTS, start with the actual words. Use supported pronunciation or timing controls, line context, editing or a different authorized take. Check that bracketed direction, markup, speaker labels and punctuation are never read aloud. A provider may ignore a tag, treat it literally or use different syntax.

| Request | Direction to try | Acceptance check |
|---|---|---|
| “More conversational” | Address one person, contract phrasing if edits are allowed, group words by meaning and let the next thought affect the previous ending. | Does the voice respond to the situation? Remove reflexive “um”, staged laughs, automatic breaths and a smile on every line. |
| “Less flat, still calm” | Keep volume restrained. Choose a single important word and let the pitch settle at the end of the thought. | The difference is audible without turning reassurance into a promotion. |
| “Punchy Shorts voice” | Start on the interesting fact, leave a small space before the reveal and align its stressed syllable to the picture. | No clipped opening, rushed number, swallowed ending or repeating trailer cadence. |
| “Explain that slowly” | Keep connected syllables together. Pause between steps and put the needed item before the action. | A listener can perform each step without replaying. Check the underlying instructions. |
| “A warning during combat” | Lead with what matters now, keep identification clear and use a contrasting sound layer. | The cue survives effects, repeated triggers, interruption and low volume. Pair it with a visual or other accessible cue. |
| “A character, not a narrator” | Define what the speaker wants, knows and withholds. Give each speaker a repeatable rhythm and response delay. | Voices remain distinct at low level. Reactions relate to the other line and mouth motion. No speaker changes mid-line. |
| “Use my language” | Preserve dialect, names and code-switches. Choose a suitable native-language voice when available. Resolve ambiguous readings in context. | A fluent reviewer can identify the intended words and register. State if that review has not happened. Avoid caricature. |
| “Keep episode one’s voice” | Compare a reference line and emotional range with the previous master. Match room, distance, level and delivery. | A pickup sits between the old lines without a jump in pitch, ambience, identity or speed. |

## Words, timing and pronunciation

- **Normalize deliberately.** Resolve whether “03/04” is a date, fraction or code before speaking it. “B12” can be a vitamin, bus or gate. Confirm a name with an approved example or the speaker when the difference matters. Keep displayed labels exact. Never infer a preferred accent from a name.
- **Use a small pronunciation list.** Keep the displayed spelling, intended reading, locale, example in a sentence and source of confirmation. Test initials, acronyms, currencies, negatives, decimals, units and quoted words in the full phrase. For listening checks, distinguish “8” versus “eight” from a true number error.
- **Use only supported controls.** A phoneme represents a speech sound. A lexicon maps words to pronunciations. Prosody is melody, stress, rhythm and timing. SSML is markup some engines use for those controls. Compare [W3C SSML](https://www.w3.org/TR/speech-synthesis11/), [Azure’s implementation](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/speech-synthesis-markup) and [ElevenLabs model-specific practices](https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices). Test short examples before applying them across a script.
- **Time the actual read.** In take B, the 15-word line about the train took 5.125 seconds. It will overrun a 4-second slot by 1.125 seconds, even before room for the cut. Try an alternate performance, start under an earlier shot or extend the visual if allowed. When both timing and wording are locked and still conflict, state the measured gap and ask which can change. Avoid indiscriminate speed-up.
- **Segment at thought boundaries.** Keep neighboring context for short pickups. Retain lead-in and tail for editing, protect consonants and preserve natural rests. For a chapter, audition the beginning, a middle transition and the end, then listen through the delivery. Check repetitions, missing phrases, name drift and fatigue.

## Diagnose the sound

| What you hear | First thing to isolate | Correct and recheck |
|---|---|---|
| Same rise and fall on every sentence | Repeated syntax, identical short chunks or a voice mismatched to the job | Compare one connected paragraph with separated lines. Vary emphasis through intention. Keep the approved style. |
| Wrong stress, a strange pause or a word read twice | Synthesis text, punctuation, ambiguous spelling and chunk joins | Verify intended reading. Regenerate the smallest coherent phrase with context. Listen through both boundaries. |
| Metallic, watery or buzzy vowels | Listen to dry source, processed voice and encoded export separately | Try a cleaner take or less aggressive denoising, time stretching, compression or encoding. Avoid processing the whole track for one word. |
| Harsh “s”, blasts of air, clicks or chopped endings | Check sibilance, plosives, peaks and edit points | Use a precise gain edit, light de-essing or short crossfade where needed. Keep articulation. Recheck after encoding. |
| Insert sounds like a different room | Compare voice, distance, spectral balance, level and ambience around the cut | Return to the same voice and context. Match room tone and use a natural gap. Avoid adding artificial hiss as camouflage. |
| Music eats the words | Listen in mono and at a modest level. Check the original voice alone. | Lower or automate competing music and effects under speech. Keep meaningful cues audible. Test after the music returns. |
| Words match but the feeling is wrong | Listen without reading the script. Describe intent at the turning point. | Redirect one beat. Try a more suitable voice if permitted. A transcript cannot settle acting quality. |

**Mix terms.** Timbre is the color of a voice. EQ changes frequency balance. Compression reduces level differences. De-essing tames excessive sibilance. Ducking lowers a competing track while speech is present. A crossfade blends adjoining clips. LUFS measures perceptual loudness over a defined interval. True peak estimates inter-sample peaks. A sample peak in dBFS alone cannot establish loudness or true peak. Follow the actual delivery spec. [ITU BS.1770](https://www.itu.int/rec/R-REC-BS.1770/en) defines measurement methods and [EBU R128](https://tech.ebu.ch/publications/r128) describes a broadcast recommendation. There is no single target for every platform.

## Verify the delivered performance

- **Words.** Compare actual audio to the approved script. Use transcription or alignment to flag differences, then listen at each suspected time. Check names, numbers, omissions, negations, duplicated lines and speaker changes manually. A recognizer can miss homophones and normalize punctuation.
- **Intent.** Listen once without the text. Who is the listener? Where is the change in thought? Compare a close alternative at similar loudness when the choice is uncertain. Avoid attributing taste to the user without approval.
- **Mix and timing.** Inspect the full master, final encode, joins, sync, intelligibility over backing audio, beginning and end. Check a small speaker, headphones and mono when available. Report actual tests separately from approximations. Verify format, sample rate, channel layout, duration, clipping and any requested loudness limits.
- **Access and delivery.** Supply the requested master, separate dry voice if appropriate, approved text and checked [captions](https://www.w3.org/WAI/media/av/captions/) or transcript. Label synthetic speech appropriately. Record unresolved words, timing compromises or reviews still needed. If listening is unavailable, state that clearly. Do not describe a waveform as a heard performance.

See [the listening library](media-references.md) for contrasting examples. [Research on naturalness and appropriateness](https://arxiv.org/abs/2606.31729) and [prosody diversity](https://arxiv.org/abs/2509.19928) motivates separate checks for signal quality, expressiveness and suitability. [OpenAI’s voice guidance](https://developers.openai.com/api/docs/guides/custom-voices) is a provider example of consent and transparency requirements. Check the current provider and destination for the actual job.
