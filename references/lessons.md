# Lessons from production

Use these cases as diagnostic patterns. All scenarios and numbers here are illustrative.

| Symptom | What to check | Correction |
| --- | --- | --- |
| The hook reads well on paper but feels vague | Freeze the first frame. Can a viewer point to the thing the line describes? | Name the visible detail and let the last shot answer the opening. |
| The cover reveals the joke | Compare the cover with the last shot. | Show the setup and reserve the reveal for the edit. |
| The opening disappears in a fade | Watch the first second muted on a small screen. | Start with the readable frame or shorten the fade. |
| The caption checker asks for a name or number | Read the actual sentence aloud. | Keep a specific gesture or detail. Avoid inventing facts for a score. |
| A location prompt gets no replies | Compare its first frame with the retention curve. | Introduce the benefit earlier. Average watch alone cannot establish exposure. |
| A popular clip produces few follows | Check attributed follows and reach at a comparable age. | Test a repeatable series premise. Keep the view count separate. |
| Two variants appear to differ | Review mode, age, audience, cover, sound and timing. | Isolate one change and repeat on fresh material. |
| Public reposts and dashboard shares disagree | Record the exact labels and collection times. | Keep distinct metrics and preserve both readings. |
| A scheduler rejects a tag | Check whether the post exists and inspect the validation message. | Correct the offending field and retry only within the approved scope. |
| A downloaded reference looks familiar | Trace the file, audio, rights and source. | Use original footage and adapt a general technique. Check account notices separately. |
| A phone recording looks washed out | Inspect HDR transfer, primaries and levels. | Test a managed conversion and compare the encoded result. |
| A title shakes with the footage | Check the order of stabilization and compositing. | Stabilize picture first, then add text. |
| A slow-motion shot bends fingers or railings | Compare native frames and interpolated frames. | Use a gentler speed change or native slow motion. |
| Captions hide behind an overlay | Inspect the final composite, including its edges. | Apply captions after overlays. Rebuild from the locked cut. |
| A word jumps while typing | Check alignment against partial text width. | Anchor the complete line and reveal through a mask. |
| A name or local expression is wrong | Compare the transcript to the recording. | Correct it manually and use a multilingual model where needed. |
| A font changes between preview and export | Inspect glyph coverage and browser font loading. | Bundle a permitted font, wait for loading and test complex scripts. |
| Audio starts late | Check source track offset, file lead-in and event frame. | Align the actual transient and verify the encoded output. |
| Music disappears after adding a sound | Check whether the editor replaced the existing track. | Mix the cue with the original bed and recheck the last seconds. |
| A voice becomes hard to hear | Listen to the voice and bed separately. | Lower the bed and remove competing effects. |
| A silent master contains a muted audio track | Count streams. | Export with audio disabled and check again. |
| AAC export stalls on a mono cue | Test a short audio-only encode at a different bitrate. | Use a supported mono bitrate or explicitly select stereo for a 192 kbps mix. |
| A cut clicks or the ending drops out | Listen across joins and inspect the last seconds. | Restore ambience, add short fades and pad the stem to picture length. |
| A motion preview looks right but the export differs | Seek directly to the same frame. | Use one deterministic clock, local assets and fixed seeds. |
| A render stalls or consumes excessive space | Check disk, cache, browser and model requirements. | Test a short span and clean verified scratch files. |
| A specialist fails to start | Check the error and the task size. | Retry once with a small fresh brief, then use a local fallback. |
| A checker passes every file | Test a known mismatch. | Assert the exact symptom, then verify a good file passes. |

For any repeatable failure, save the smallest example, expected behavior, actual result, correction and recheck. See [engineering](engineering.md).
