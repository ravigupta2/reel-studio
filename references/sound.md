# Audio, music and synchronization

## Choose the sound before editing

Pick silence, location audio, narration, music, effects or a deliberate combination. Label the intended listening experience and the silent viewing experience. Keep the original recording, isolated voice, ambience, music and effects as separate files. Check for incidental music in location recordings.

For an original instrumental, use the host's available music tool with a description of mood, instruments, pace, duration and the reveal. Example prompt — “Twelve seconds of sparse plucked strings, a soft pulse, a pause at eight seconds and a gentle ending. Instrumental.” Avoid requests to reproduce a particular recording, melody or recognizable signature. Use an authorized local music file when supplied. Record source, terms and credits. Confirm permitted use separately for organic posts, advertising, commercial projects and other platforms.

For platform music, export a clean picture master with permitted dialogue or ambience as needed. Record the intended track, excerpt start and picture cue. Check availability for the destination account and intended use in the composer. Preview alignment at the first accent and the ending before posting. Keep any authorized monitoring copy private. Verify that picture timing matches across versions.

## Voice

Record a short audition with the actual names and difficult words. Check pronunciation, pacing, room tone and breaths. Use an authorized preset or a voice with consent for the intended use. Verify output rights and disclosure requirements. Keep system speech used for timing private unless redistribution is permitted. Rebuild captions and timing after replacing a scratch voice.

## Effects

Watch the locked picture. Mark the action and frame. Choose one meaningful sound first. Describe the object, material, action and distance. Try “one dry wooden latch click, close, soft, no room echo.” Generate several takes or record your own. For library audio, check the source license and attribution requirements directly. Keep the source URL, creator credit, license, download date and edit history in the private project. A preview conversion to WAV cannot restore lost detail.

For each cue record event time, file, duration, transient time inside the file, gain, fades and source. Place the file at event time minus transient time. A click at 0.142 s inside a file for a 1.000 s reveal starts at 0.858 s. If the start is negative, trim the lead-in or add picture pre-roll. Recheck after every picture change.

## Mix

Use 48 kHz working audio. Match ambience across cuts, fade abrupt edges and lower music beneath speech. Check mono compatibility, clipping and the last audible frame. For a full mix, use roughly −14 LUFS integrated and a ceiling of −1.5 dBTP as starting points. Sparse effects for later music placement can be much quieter. Listen on headphones and a phone. Inspect the encoded mix, then compare the isolated stem if other sounds mask the sync point.

Use the [cue mixer](../scripts/mix_cue.py) with a timed effect or a prepared stem. It preserves the picture stream, mixes the first existing audio track when present and pads to picture length. Use fresh output names.

```sh
python3 scripts/mix_cue.py cut.mp4 click.wav mixed.mp4 --at 1 --sync 0.142 --gain -8
python3 scripts/mix_cue.py cut.mp4 effects.wav finished.mp4 --at 0 --gain -6
ffmpeg -hide_banner -nostats -i mixed.mp4 -af ebur128=peak=true -f null -
```

A sample limiter cannot guarantee a true peak ceiling. Check duration and peak after encoding. See [local tools](setup.md) and [connected services](mcp.md).
