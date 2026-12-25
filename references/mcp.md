# Connected tools and MCP

Model Context Protocol (MCP) lets an agent discover tools exposed by a server. A hosted integration may expose similar actions through a connector. Use the actual tool list and input schema in your host. Product access, model availability and costs vary. Keep credentials in the host's secret store or environment. Never commit a token, private endpoint, recording key or machine-specific config.

## Connect and verify

1. Install the provider's official integration or its documented server. For a local server, use an absolute executable path in the host configuration. For a hosted service, sign in through the provider. Restrict file access to the project and approve any upload of source material.
2. Restart the session, list tools and check capabilities. Test a harmless read or a synthetic asset. Check storage, quotas and rights before generation.
3. Save the selected tool, model, inputs, output settings, job ID, status and asset location in the private brief. For asynchronous jobs, poll the existing task before retrying. Download or save authorized outputs to the project and verify them independently.
4. If the server is unavailable, use the local path in [setup](setup.md). A command line application can work without an MCP bridge.

## Media connections

| Connection | Typical actions and use | Local fallback |
| --- | --- | --- |
| Video Understanding | Get metadata, view a selected interval, identify shots, text, sound and uncertainties. Confirm precise boundaries against decoded frames. | ffprobe, FFmpeg contact sheet, rea-video |
| Image generation | Create original stills, backgrounds or art. Specify aspect, subject, lighting, safe space and continuity. Review unwanted lettering and artifacts. | Original photos, illustrations, CSS or Blender |
| Sound | Use generate_audio for original music, ambience, effects or speech. Describe duration, acoustic traits and cue points. Retrieve the result by job ID. Check the actual length and sound before mixing. | Authorized audio, recording, Earshot effects |
| ElevenLabs | Use creative_generate_speech for a voice audition, creative_transcribe_audio for speech, creative_generate_image or creative_edit_image for stills and creative_generate_video for a short shot. Check language, consent, credits and output. | Record narration, faster-whisper, local illustration |
| Kling AI | Check credits first. Choose text_to_video or image_to_video, supply authorized inputs and specify motion, duration and aspect. Use query_tasks to track the result. Inspect a draft before final generation. | Animate the still in HyperFrames or Remotion |
| Browser or desktop control | Inspect a timeline, cover or platform preview when a direct integration lacks the function. Verify actual UI state before changes. | Local editor and manual review |

For speech, test a short phrase before generating a full take. For visuals, check consistency across shots. For music, prefer the host's original music generator when available and respect an explicitly chosen composition workflow. Keep platform tracks within their permitted scope.

## Local audio server

After installing Earshot with the listening and MCP extras, run its doctor command. The synthesis path uses no listening models. Listening can require several gigabytes of storage. Use the installed interpreter from the audio environment.

```sh
codex mcp add earshot -- /absolute/path/to/python -m earshot mcp
codex mcp list
```

If the server reports a missing MCP package, install the MCP extra in the same environment as Earshot. Test with `python -m earshot mcp --tools` before connecting.

Use a writable cache directory for the audio environment. For a first test, call measure with the absolute path of a short WAV. Use make for a cue, measure for timing, describe for a rough label and compare for takes. Confirm by ear. A classifier cannot determine license or ownership.

## 3D servers

The reference toolchain used Sculta 0.4.7, Hullyeah 0.4.0, Bonedry 0.2.0, Jolteon 0.1.0, Blender 5.3.1 and BlendRelay 1.0.0. Obtain compatible binaries from each project's official releases or build instructions. Verify the architecture and release checksums. Keep the tools in a dedicated directory. The local executables are separate from the skill.

```sh
codex mcp add sculta -- /absolute/path/to/sculta-mcp
codex mcp add hullyeah -- /absolute/path/to/hullyeah-mcp
codex mcp add bonedry -- /absolute/path/to/bonedry mcp
codex mcp add jolteon -- /absolute/path/to/jolteon-mcp
codex mcp list
```

For a quick local smoke test, run these commands in an empty directory with the executables on PATH. The solid is a unit cube. Welding joins coincident vertices split during export.

```sh
echo 'box(1,1,1)' | sculta eval --out box.glb -
hullyeah eval --in box.glb -e 'weld(eps=1e-4)' --out welded.glb
hullyeah inspect welded.glb
jolteon render welded.glb --mode fast --out cube.png
```

Check for a closed surface with zero boundary edges and inspect the rendered cube. For Bonedry, create a file named `slider.bd` and run `bonedry eval slider.bd`. The expected result has two links and one joint.

```text
asm=assembly() | part_box("base",size=(1,1,1)) | part_box("slide",size=(1,1,1),at=(0,0,1))
rig=asm | rig_from_parts(root="base") | joint("rail",parent="base",child="slide",type="slider",anchor=(0,0,1),axis=(1,0,0),range=(0,1))
```

Use inspect to read state, eval for a small operation, tx for related changes and export for a supported interchange file. Inspect the current server schema before sending code or committing changes. Save a checkpoint at each stage.

1. **Sculta** — Build the solid and confirm dimensions and axes.
2. **Hullyeah** — Convert the geometry to a mesh. Check triangle count, normals and whether the surface is closed.
3. **Bonedry** — Define the mechanism, such as a sliding joint. Verify travel limits and inspect the start, middle and end poses.
4. **Jolteon** — Test camera, light and material with one still. CPU rendering is an option. For a source checkout with Rust and Cargo, build with `cargo build --release --bin jolteon --bin jolteon-mcp`. Test a supported saved scene with `jolteon render scene.blend --mode pt --out scene.png`.
5. **Blender and BlendRelay** — Assemble the scene, animate, inspect and render. Use Blender alone if a specialist server is missing.

Open Blender once. Confirm that the configured executable exists and points to the intended installation. A successful tools/list response only verifies the server. Check the active Blender session separately. If the connection is refused, verify the extension is enabled, the runtime is running and Blender and the gateway use the same data directory. The isolated test used Blender 5.2.6. After connecting, list the sessions and inspect the factory scene before editing a project. With Python 3.11+ and uvx available, run the setup below. Restart Blender, enable the extension, open the viewport sidebar and connect in the BlendRelay tab.

```sh
uvx blendrelay-mcp setup
codex mcp add blendrelay -- uvx blendrelay-mcp mcp
codex mcp list
```

List sessions, inspect the active scene and create a checkpoint. Use build_scene_batch for a new scene, mesh_edit for selected geometry and execute_blender_python for reviewed scene operations. Validate selection before local edits. Capture the viewport and a camera preview. Save the editable scene and render an image sequence for resumable production. Encode only after checking the first, middle and final frames.
