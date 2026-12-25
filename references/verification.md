# Verification scope

The minimum installation is Python plus FFmpeg and ffprobe. All tests used synthetic material. No private footage, connected publishing account or generation service is required to run the included scripts.

## Repeat the main checks

Run from a fresh clone. Confirm that the demo reports 1080 × 1920, 30 fps, 180 frames, six seconds, H.264 and one AAC stream.

```sh
python3 scripts/demo.py
python3 scripts/check_export.py studio-demo.mp4 --seconds 6 --audio present
python3 scripts/breakdown.py studio-demo.mp4 analysis
```

Expect a 12-frame sheet and zero candidate cuts in the demo. Repeat the export check with `--audio absent` and expect a nonzero exit code. This verifies that the checker can detect a mismatch. The demo and analysis refuse to overwrite their outputs.

For a known cut, build a synthetic two-shot file and check the resulting CSV.

```sh
ffmpeg -n -f lavfi -i color=red:s=360x640:r=30:d=1 -f lavfi -i color=blue:s=360x640:r=30:d=1 -filter_complex "[0:v][1:v]concat=n=2:v=1:a=0" -c:v libx264 -pix_fmt yuv420p two-shots.mp4
python3 scripts/breakdown.py two-shots.mp4 two-shot-analysis
```

Expect one candidate at 1.0 s. Thresholds are heuristic on real footage.

## Optional integration checks

These are separate from the base installation. Availability depends on your environment.

| Area | Observed in the reference environment |
| --- | --- |
| Video | FFmpeg and ffprobe decoded the outputs. A frame-accurate two-second trim and a subtitle burn-in passed export checks. Video Use packed a synthetic word transcript. PyAV and Pillow extracted a preview. rea-video read the metadata. The local faster-whisper model ran inference on the synthetic clip. Speech accuracy was outside the test. |
| Motion | HyperFrames and GSAP rendered the sample with Chrome. A separate first prototype raised a nesting warning. |
| Audio | Earshot generated a shutter. SFXWright registered, checked and placed it and generated cues and credits. The mixer passed with an existing bed and with silent picture. |
| MCP | Sculta, Hullyeah, Bonedry and Jolteon returned inspection results. Earshot measured a sound after installing its MCP extra. BlendRelay listed a live Blender session and inspected the factory scene. |
| 3D | Sculta exported a solid. Hullyeah welded the mesh. Bonedry built a two-link slider. Jolteon rendered a still. Blender rendered a factory scene separately. |
| Hosted tools | Sound returned an effect. Video Understanding returned synthetic frames. ElevenLabs and Kling responded to account checks. |

A server responding to discovery does not prove every operation works. The first BlendRelay connection failed with the runtime offline. An isolated session with Blender 5.2.6 and a running gateway passed scene inspection. Kling generation required credits. Hosted speech, commercial music licensing, other operating systems and live social posting were outside the verified run. Third-party tools and agent integrations may change independently.
