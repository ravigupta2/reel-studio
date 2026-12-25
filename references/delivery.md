# Delivery and publishing checks

1. Confirm the approved cut, dimensions, rate, expected frame count and sound choice. Pick a fresh output filename. For a common vertical master use MP4, H.264, square pixels, yuv420p and AAC if sound is intended. Preserve the requested rate and color treatment.
2. Run the [export checker](../scripts/check_export.py). Use the actual brief values. Use a rational rate such as 30000/1001 for fractional video. Supply an explicit frame count when rounding duration would be ambiguous.

```sh
python3 scripts/check_export.py cut.mp4 --seconds 12 --fps 30 --frames 360 --audio present
python3 scripts/check_export.py silent.mp4 --seconds 12 --fps 30 --frames 360 --audio absent
```

The script probes stream properties, counts decoded video frames and decodes the whole picture and audio. A mismatch returns a nonzero exit code. Its duration tolerance is one frame. It expects one picture stream and zero or one audio stream. Average fps alone cannot establish constant cadence. Check frame timestamps separately for variable-rate sources. Inspect codec, pixel format and color tags against the brief.

3. Sample actual rendered frames. At 30 fps, use frames 89, 90 and 91 around a three-second cut. Use a smaller preview for a phone-sized reading check.

```sh
ffmpeg -n -v error -i cut.mp4 -vf "select=eq(n\,90),scale=270:480" -frames:v 1 boundary.png
```

4. Watch the whole export muted. Read the opening in its available time. Check the promised result, line breaks, contrast, face crop, controls, overlays, last frame and loop. Repeat with audio. Confirm speech, transients, music entry, loudness, fades and sync. A present track may contain silence.
5. Confirm asset rights, attribution, consent and platform disclosure rules for the destination. Review any generated visual or voice that could be mistaken for a real event. Check recommendation eligibility and content notices separately. Resolve rights questions before release.
6. With explicit permission, verify the chosen account, file, cover, caption, audience, trial mode, tags, location, time zone, cross-posting and reply settings. Confirm platform status and record the result. If a request fails, check scheduled and published items before retrying. Save the live permalink only after publication.

Record the actual checks, unresolved issues and what needs a platform preview. A successful decode establishes file readability. Human review establishes whether the story and mix work.
