"""Add a timed sound to an MP4, preserving the picture and any first audio track."""
import argparse
import json
import math
import shutil
import subprocess
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path)
    parser.add_argument("sound", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--at", type=float, required=True, help="Picture event in seconds")
    parser.add_argument("--sync", type=float, default=0, help="Time of the transient inside the sound")
    parser.add_argument("--gain", type=float, default=-8, help="Effect gain in dB")
    args = parser.parse_args()
    if not all(shutil.which(name) for name in ("ffmpeg", "ffprobe")):
        parser.error("Install FFmpeg and ffprobe on PATH.")
    if not args.video.is_file() or not args.sound.is_file():
        parser.error("Both input files must exist.")
    if args.output.suffix.lower() != ".mp4" or args.output.exists():
        parser.error("Choose a fresh MP4 output path.")
    if not all(math.isfinite(value) for value in (args.at, args.sync, args.gain)):
        parser.error("Timing and gain must be finite.")

    def streams(file):
        result = subprocess.check_output([
            "ffprobe", "-v", "error", "-show_streams", "-of", "json", str(file.resolve())
        ])
        return json.loads(result)["streams"]

    source = streams(args.video)
    picture = next((s for s in source if s["codec_type"] == "video"), {})
    effect = next((s for s in streams(args.sound) if s["codec_type"] == "audio"), {})
    duration = float(picture.get("duration", 0))
    effect_duration = float(effect.get("duration", 0))
    if not 0 <= args.sync <= args.at < duration or args.sync >= effect_duration:
        parser.error("Use known durations and a cue inside both files. Trim excess lead-in first.")
    delay = round((args.at - args.sync) * 48000)
    filters = f"[1:a:0]aresample=48000,volume={args.gain}dB,adelay={delay}S:all=1[cue];"
    if any(s["codec_type"] == "audio" for s in source):
        filters += "[0:a:0]aresample=48000[bed];[bed][cue]amix=inputs=2:normalize=0:duration=longest,"
    else:
        filters += "[cue]"
    filters += f"apad=whole_dur={duration},alimiter=limit=0.79:level=0:latency=1,atrim=duration={duration}[mix]"
    subprocess.run([
        "ffmpeg", "-n", "-v", "error", "-i", str(args.video.resolve()), "-i", str(args.sound.resolve()),
        "-filter_complex", filters, "-map", "0:v:0", "-map", "[mix]", "-c:v", "copy",
        "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "192k", "-movflags", "+faststart", str(args.output.resolve()),
    ], check=True)
    print(f"Placed cue at {delay / 48000:.6f}s for event at {args.at:.6f}s. Check the encoded mix.")


if __name__ == "__main__":
    main()
