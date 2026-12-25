"""Create a reference contact sheet and a list of possible hard cuts from local video."""
import argparse
import csv
import json
import math
import re
import shutil
import subprocess
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path)
    parser.add_argument("output", type=Path, help="New directory for the analysis")
    parser.add_argument("--threshold", type=float, default=0.35, help="Scene change sensitivity, 0 to 1")
    args = parser.parse_args()
    if not args.video.is_file() or not 0 < args.threshold < 1:
        parser.error("Provide a video and a threshold strictly between 0 and 1.")
    if args.output.exists():
        parser.error("Choose a new output directory.")
    if not all(shutil.which(tool) for tool in ("ffmpeg", "ffprobe")):
        parser.error("Install FFmpeg and ffprobe on PATH.")
    source = str(args.video.resolve())
    data = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", "v:0", "-show_streams",
        "-show_format", "-of", "json", source,
    ]))
    if not data["streams"]:
        parser.error("No video stream found.")
    stream = data["streams"][0]
    seconds = float(stream.get("duration", data["format"].get("duration", 0)))
    if not math.isfinite(seconds) or seconds <= 0:
        parser.error("This workflow requires a known duration.")
    args.output.mkdir(parents=True)
    # Sample 12 evenly spaced frames. The sheet reads left to right.
    sheet = (
        f"setpts=PTS-STARTPTS,scale=180:320:force_original_aspect_ratio=decrease,"
        f"pad=180:320:(ow-iw)/2:(oh-ih)/2,setsar=1,"
        f"fps=12/{seconds}:start_time=0,tile=4x3"
    )
    subprocess.run([
        "ffmpeg", "-nostdin", "-n", "-v", "error", "-i", source, "-map", "0:v:0",
        "-vf", sheet, "-frames:v", "1", str(args.output / "sheet.png"),
    ], check=True)
    if not (args.output / "sheet.png").is_file():
        parser.error("No frames were available for the sheet.")
    # A large visual change is a clue. Check the adjacent frames before labeling a cut.
    result = subprocess.run([
        "ffmpeg", "-nostdin", "-v", "info", "-i", source, "-map", "0:v:0",
        "-vf", f"setpts=PTS-STARTPTS,scale=320:-2,select='gt(scene,{args.threshold})',showinfo",
        "-an", "-f", "null", "-",
    ], text=True, capture_output=True, check=True)
    cuts = [float(value) for value in re.findall(r"\bpts_time:([\d.eE+-]+)", result.stderr)]
    with (args.output / "cuts.csv").open("x", newline="", encoding="utf-8") as report:
        writer = csv.writer(report)
        writer.writerow(["candidate_seconds"])
        writer.writerows([[value] for value in cuts])
    summary = {
        "seconds": seconds, "size": [stream["width"], stream["height"]],
        "average_fps": stream.get("avg_frame_rate"), "threshold": args.threshold,
        "candidate_cuts": len(cuts), "sheet_order": "left to right, top to bottom",
    }
    (args.output / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
