# Reverse-engineer a video

Use a video you can access and are authorized to analyze. Work from a local file, an authorized upload or a supported connector. For a public reference, observe the technique and credit its source. Build the new edit with original or licensed material.

```sh
python3 scripts/breakdown.py reference.mp4 analysis
```

Open the 12-frame sheet, then inspect cuts.csv for candidate changes in picture. The sheet shows the full clip at evenly spaced intervals. The script also records size, duration, average frame rate and sensitivity. Use a new output directory for each pass. Lower the threshold to catch subtler changes or raise it when movement produces too many candidates. A flash can trigger a false cut. A dissolve can go undetected. Check actual frames before and after each boundary.

## Build the shot map

| Time | Observed picture | Motion and transition | Text and sound | Story purpose |
| --- | --- | --- | --- | --- |
| 0–2 s | A closed box fills the frame | Slow push | A short question | Establish the object |
| 2–4 s | A hand lifts the lid | Cut on the gesture | A small click | Create anticipation |
| 4–6 s | A folded paper bird rises | Focus shifts to the bird | Room tone | Answer the question |

Note shot length, framing, camera direction, typography, masks, easing, color and sound accents. Keep observations separate from guesses about software or production method. For audio, use a separate listening pass. Compare the first frame with the ending. Ask which movement or edit makes the payoff clearer.

## Adapt the technique

Write a fresh brief that names the transferable idea. For example, start close on a sealed envelope, cut on the opening gesture and reveal an illustrated map. Time the new cut to the available footage and choose a new sound. Validate one difficult transition before rendering the sequence. See [production](production.md) and [effects](effects.md).

## Study the sound

Listen once without picture. Note speech, room tone, music, pauses and effects as separate events. On a second pass, mark the first audible moment of each cue and the visual action it supports. Compare these times with the shot map. A sound can lead a cut, land on it or carry over into the next shot. Describe the arrangement in words. For a new edit, record or generate a fresh cue and verify its timing with the mixer.

For deeper analysis use a connected video viewer or rea-video to inspect shots and motion. If your agent only reads text, provide the shot map and describe the images. For a vision-capable agent, attach the sheet and selected frames.
