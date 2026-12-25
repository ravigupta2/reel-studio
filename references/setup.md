# Reproduce the local workflow

## Minimal install

Install [Python 3.10+](https://www.python.org/downloads/) and an FFmpeg distribution containing ffprobe, libx264 and AAC. Use the package manager for your operating system or the [FFmpeg download page](https://ffmpeg.org/download.html). Check both binaries in the same shell used for rendering.

```sh
python3 --version
ffmpeg -version
ffprobe -version
ffmpeg -filters
ffmpeg -encoders
```

On macOS with Homebrew, run `brew install python ffmpeg`. On Debian or Ubuntu, use `sudo apt install python3 ffmpeg`. On Windows, install Python and a full FFmpeg build from the links above and add both executables to PATH. Reopen the terminal after installation. Check that the chosen build contains libx264 and AAC. For subtitle rendering check for libass as well.

Run the [demo](../scripts/demo.py) from an empty folder. For an existing authorized clip, inspect its tracks and trim an accurate six-second segment. This command preserves the first audio track if present.

```sh
ffprobe -v error -show_streams -show_format -of json input.mp4
ffmpeg -n -i input.mp4 -ss 2 -t 6 -map 0:v:0 -map "0:a:0?" -vf "scale=1080:1920:force_original_aspect_ratio=decrease:force_divisible_by=2,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30" -c:v libx264 -pix_fmt yuv420p -c:a aac -ar 48000 cut.mp4
```

This example assumes square pixels and SDR. For a fill crop, scale to cover and crop around the subject. Use `-an` instead of the audio mapping and encoding flags for silence. Check the resulting file with [delivery](delivery.md). Verify filters such as drawtext, subtitles, ass, vidstabdetect, vidstabtransform and zscale before using them. Builds differ.

## Titles, captions and previews

Use a UTF-8 subtitle file with the approved words and timings. Keep a clean master for later revisions. Run this from the folder containing the subtitle file. Check whether the build includes libass and whether the selected font supports every character.

```sh
ffmpeg -n -i cut.mp4 -vf "subtitles=lines.srt" -c:v libx264 -pix_fmt yuv420p -c:a copy captioned.mp4
ffmpeg -n -i cut.mp4 -vf "fps=2,scale=180:320,tile=4x3" -frames:v 1 contact.png
```

For a single title, use a short subtitle cue from frame one or composite a transparent title image. For animated text, render an alpha layer with a fixed anchor and place it over the stabilized picture. Keep a record of the exact font and its license. For a cut list, extract each interval at the same size, rate, color and audio layout before concatenating. Inspect each join and create captions from the final sequence.

## Optional video environment

Use separate environments for video and audio. The reference setup used Python 3.12, Node 22.12+, FFmpeg 9.0 for some renders and 9.1 for independent review. These are reproduction notes. Use supported versions on your system.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install faster-whisper av Pillow imageio imageio-ffmpeg playwright
python -m playwright install chromium
```

On Windows use `.venv\Scripts\Activate.ps1` in PowerShell. Use Pillow for covers and contact sheets, PyAV for frame and timestamp inspection, Playwright for browser previews and imageio-ffmpeg to locate a bundled FFmpeg when needed. Install OpenCV and SciPy for tracking and curve fitting. Use yt-dlp only for permitted metadata or authorized media.

For word-level local transcription, run this in the environment. The first model load may download weights. Choose a multilingual model for mixed speech. The example prints words for review.

```python
from faster_whisper import WhisperModel

model = WhisperModel("small", device="cpu", compute_type="int8")
segments, info = model.transcribe("input.mp4", word_timestamps=True)
for segment in segments:
    for word in segment.words:
        print(round(word.start, 3), round(word.end, 3), word.word)
```

For a second audio track, extract it first with `ffmpeg -n -i input.mp4 -map 0:a:1 -ac 1 -ar 16000 speech.wav`. Confirm speaker identity manually. For Video Use, install its own dependencies, convert word timing to the expected transcript schema, pack takes, inspect a timeline filmstrip, write the edit decision list and render a draft with subtitles. Use its hosted transcription route only with authorization.

## HTML and React motion

In a separate project, install the renderer and animation libraries. The reference versions are listed for reproducibility. Check the Node version used by the terminal. For the tested HyperFrames render, Node 24 and a local Chrome installation worked.

```sh
npm init -y
npm install hyperframes@0.9.96 gsap@3.15.1 three@0.187.0 playwright@1.65.1
npx playwright install chromium
npx hyperframes --help
```

Follow the [HyperFrames quickstart](https://hyperframes.heygen.com/quickstart) for a composition. Use local assets and a seekable timeline. Preview, then run `npx hyperframes render composition --output motion.mp4`. For reusable React scenes, scaffold a separate project with `npx create-video@latest`, open the preview and run `npx remotion render` with the chosen composition and output. Save dependency locks with the project.

## Optional effects environment

Install Earshot from the official source linked by its documentation. A similarly named package may be unrelated. Use the synthesis-only install for local effects. From an official source checkout, run `python -m pip install .` for synthesis or `python -m pip install ".[listen,mcp]"` for the additional services. Add listening and MCP extras only if needed. Consult [connected tools](mcp.md).

```sh
earshot doctor
earshot make "camera shutter" -o click.wav --seed 7
earshot make --help
earshot describe --help
```

For SFXWright, use its own script entry point and dependency instructions. In the example, replace the script path with the installed copy. Start with a reviewed WAV in a new project directory.

```sh
sfx() { python /path/to/sfxwright/scripts/sfx.py "$@"; }
sfx doctor
sfx init sounds.json --project demo --use video --commercial yes --frame-rate 30
sfx add sounds.json reveal --event "Reveal" --kind one-shot --length 0.491 --at 1 --sync-point 0.142 --gain -8 --route earshot
sfx register sounds.json reveal click.wav
sfx ship sounds.json
sfx place sounds.json --out effects.wav --sr 48000
sfx doc sounds.json --kind cue --out cues.md
sfx doc sounds.json --kind credits --out credits.md
```

Use the actual length, route, license and transient of the chosen take. Keep source sidecars. For recorded material, search Openverse audio with a public query, check the original listing and license, then use the authorized file. For a timed effects stem, follow [sound](sound.md) with `--at 0` because placement is already complete.
