<img src=".claude-plugin/icon.png" width="88" height="88" alt="Reel Studio icon">

# Reel Studio

[![Reel Studio on Product Hunt](https://api.producthunt.com/widgets/embed-image/v1/featured.svg?post_id=1392099&theme=light)](https://www.producthunt.com/products/reel-studio-2?embed=true&utm_source=badge-featured&utm_medium=badge&utm_campaign=badge-reel-studio-4)

**Reel Studio is an open-source Claude plugin and Codex skill for short-form video editing.** Plan Instagram Reels, YouTube Shorts and TikTok videos with timed shot lists, motion graphics and sound cues.

Bring a raw clip, a rough idea or a creator’s Reel you want to study. Reel Studio helps you work out what makes the edit work, build your own version from original footage and check the finished file before it goes live.

Use it with **Claude Code, Codex, ChatGPT or another AI assistant**. Agents with shell access can run the included tools. In a chat-only assistant, use the guides to plan your edit and run the commands locally.

[Install in Claude](#claude-web-and-desktop) · [Claude Code](#claude-code-plugin) · [Codex](#codex) · [Try the demo](#try-it-locally) · [Reverse-engineer a Reel](#reverse-engineer-a-reel) · [Explore the tools](#whats-inside)

[![Four frames from a Reel Studio motion demo. A yellow circle shrinks, returns to full size and triggers a sound cue at three seconds.](examples/preview-sheet.png)](examples/sample.mp4)

[Watch or download the six-second Reel with sound](examples/sample.mp4) · 1080 × 1920 · 30 fps · 180 frames

## What you can make

- **Edit raw footage.** Choose the strongest take, trim dead space, reframe for vertical video, match cuts to gestures and keep dialogue in sync.
- **Reverse-engineer a creator’s Reel.** Map the opening, cuts, camera moves, transitions, typography, sound cues and payoff. Turn those observations into a new edit using your own material.
- **Animate a story.** Build kinetic captions, layered photos, illustrated scenes, product demos and 3D shots. Try 20 effects, including title orbits, zoom-throughs, ribbon wraps and text behind a presenter.
- **[Make a voxel song reel](references/voxel.md).** Generate an eight-shot timeline, sync words to music and finish with a heart reveal and an optional comment prompt.
- **Design the sound.** Plan narration, music, ambience and effects. Place a sound on a specific frame, preserve the existing audio and check the final mix.
- **Prepare the post.** Make a cover, caption, alt text and companion carousel. Review the crop, rights, sound, audience and publishing settings. Publish through an authorized connection or finish in your app.
- **Learn from the result.** Compare opening variants at the same age. Use reach, shares, retention and attributed follows to decide what to test next.

## Install

Choose one installation method. If you already have the standalone skill, disable it before enabling the plugin.

### Claude web and desktop

1. Open [Plugins](https://claude.ai/plugins) in Claude.
2. Select **Add → Add marketplace → Add from a repository**.
3. Paste `ravigupta2/reel-studio` and add the marketplace.
4. Open **ravigupta2-tools**, select **Reel Studio** and click **Install**.

Start a new chat and try this prompt.

> Use Reel Studio to plan a 15-second vertical video of my morning coffee routine. Give me a shot list, timing and sound cues.

If your organization restricts marketplaces, ask an admin to allow this repository. For hands-on editing with the Python scripts, see [local setup](#try-it-locally).

### Claude Code plugin

Run these commands inside Claude Code to install directly from this repository.

```text
/plugin marketplace add ravigupta2/reel-studio
/plugin install reel-studio@ravigupta2-tools
```

To receive updates, open `/plugin`, select **Marketplaces → ravigupta2-tools** and enable **Auto-update**. Claude Code checks for updates after startup. Run `/reload-plugins` after an update finishes or start a new session to load it.

The marketplace and plugin share this repository's root. Each commit on the default branch can supply a new version. Keep the version field out of both manifests so Claude Code can use the Git revision. See [Claude Code plugin updates](https://code.claude.com/docs/en/plugins/install#turn-auto-update-on-or-off-for-a-marketplace).

### Claude Code standalone skill (manual updates)

```sh
git clone https://github.com/ravigupta2/reel-studio.git ~/.claude/skills/reel-studio
```

### Codex

```sh
git clone https://github.com/ravigupta2/reel-studio.git ~/.agents/skills/reel-studio
```

### Other agents and ChatGPT

For agents that support skills, copy the entire folder into the agent’s skills directory. For ChatGPT or another chat assistant, start with [SKILL.md](SKILL.md) and provide the relevant guides from [references](references/). Attach footage or the generated contact sheet if the assistant supports visual input.

To use the command-line tools independently, clone the repository into a working directory.

```sh
git clone https://github.com/ravigupta2/reel-studio.git
cd reel-studio
```

## Try it locally

Install **Python 3.10+ and FFmpeg with ffprobe, libx264 and AAC**. The four scripts use the Python standard library. The demo needs no API key, connected account or external footage. See [setup by operating system](references/setup.md).

From the repository root, run the following in a fresh working copy. On Windows, use `py -3` in place of `python3`.

```sh
python3 scripts/demo.py
python3 scripts/breakdown.py studio-demo.mp4 analysis
```

The first command renders a six-second motion exercise with a sound at three seconds and checks the export. The second creates a contact sheet, a list of possible cuts and a video summary. Use fresh output names for each run.

## Reverse-engineer a Reel

Ever watched a Reel twice because you wanted to know how the transition worked? Start with a video you have permission to analyze.

```sh
python3 scripts/breakdown.py reference.mp4 reference-analysis
```

Open `reference-analysis/sheet.png` and `cuts.csv`. The script samples 12 frames and flags likely changes in picture. Review the boundaries against the video. Listen for the sound that leads into each cut.

Then give your agent this brief.

> Use Reel Studio to study this reference. Show me what happens in the first second, where the edit changes pace, how the text enters and what the sound does at each reveal. Separate what you can see and hear from guesses about the tools. Build a timed plan for my footage using the same techniques and an original story.

[Full reference workflow](references/reference-video.md)

## Five more ways to use it

**Turn a folder of clips into a story**

> Group my clips by what they show. Give me two ways to start, identify the ending each would need and build a timed sequence from the one I can finish with this footage.

[See a 12-second match cut worked out shot by shot](references/beats.md).

**Compare two openings for the same clip**

> Watch the first three seconds muted. Use the [opening guide](references/openings.md) to draft ten lines and pick two that fit the footage. Show the first frame and payoff time for each. Keep the rest of the edit fixed.

**Turn a long take into a 15-second story**

> Find the strongest moment in this footage. Write ten openings that fit the first frame, rank them and preview the best two. Keep the ending and sound fixed so I can compare the openings.

**Make a photo move**

> Build a 12-second motion edit from this photo. Use a slow push, a layered paper reveal and one line of animated text. Show me the reveal first, then render the full vertical version.

**Fix a sound that lands too late**

> The visual reveal is at 3.00 seconds. The click starts 0.142 seconds into my recording. Place the recording at 2.858 seconds, keep the existing audio and check the encoded result.

```sh
python3 scripts/mix_cue.py cut.mp4 click.wav mixed.mp4 --at 3 --sync 0.142 --gain -8
python3 scripts/check_export.py mixed.mp4 --seconds 6 --fps 30 --audio present
```

## What’s inside

| Guide | What it helps you do |
| --- | --- |
| [Story and hooks](references/story.md) · [Project brief](references/brief.md) | Plan a Reel around the actual footage and write the opening and payoff together. |
| [Video editing](references/production.md) · [20 effects](references/effects.md) | Cut, caption, stabilize, animate and composite. |
| [Sound and music](references/sound.md) | Plan cues, mix audio and document sources. |
| [Tool directory](references/tools.md) · [Local setup](references/setup.md) | Choose the right editor, renderer, transcription tool or design workflow. |
| [MCP connections](references/mcp.md) | Connect optional audio, video and 3D tools. |
| [Export and publishing](references/delivery.md) | Check the finished file and prepare the post. |
| [Measurement](references/measurement.md) | Compare Reels and decide what to repeat. |
| [Examples](references/examples.md) · [Lessons](references/lessons.md) · [Debugging](references/engineering.md) | Work through sample projects and fix common production failures. |

The included scripts handle video analysis, a motion demo, timed sound mixing and export checks. Advanced rendering, speech recognition, generation and account publishing depend on your chosen tools, permissions and available services. The skill asks for explicit approval before posting or scheduling.

## Verification

The local workflow was tested on macOS with a fresh Python environment. The video breakdown detected a known cut at exactly one second and returned zero cuts for continuous motion. Silent and existing-audio mixes passed full decode. The export checker rejected an unexpected audio track.

[See the test scope and optional integration checks](references/verification.md)

## License

[MIT](LICENSE)

[Privacy policy](PRIVACY.md)
