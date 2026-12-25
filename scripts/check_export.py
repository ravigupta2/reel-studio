"""Check an exported video against its brief and decode every stream of picture and sound."""
import argparse
import json
import math
import shutil
import subprocess
from fractions import Fraction
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path)
    parser.add_argument("--size", default="1080x1920")
    parser.add_argument("--fps", type=Fraction, default=Fraction(30))
    parser.add_argument("--seconds", type=float, required=True)
    parser.add_argument("--audio", choices=["present", "absent"], required=True)
    parser.add_argument("--frames", type=int)
    args = parser.parse_args()
    if not args.video.is_file() or args.fps <= 0 or not math.isfinite(args.seconds) or args.seconds <= 0:
        parser.error("Provide a video file and positive duration and frame rate.")
    for binary in ("ffmpeg", "ffprobe"):
        if not shutil.which(binary):
            parser.error(f"Install {binary} and add it to PATH.")

    path = str(args.video.resolve())
    probe = subprocess.run(
        ["ffprobe", "-v", "error", "-count_frames", "-show_format", "-show_streams", "-of", "json", path],
        capture_output=True, text=True, check=True,
    )
    data = json.loads(probe.stdout)
    videos = [s for s in data["streams"] if s["codec_type"] == "video" and not s.get("disposition", {}).get("attached_pic")]
    audio = [s for s in data["streams"] if s["codec_type"] == "audio"]
    if len(videos) != 1:
        parser.error(f"Expected one picture stream, found {len(videos)}.")
    video = videos[0]
    size = f"{video['width']}x{video['height']}"
    rate = video.get("avg_frame_rate", "0/0")
    frames = int(video.get("nb_read_frames", 0))
    expected_frames = args.frames if args.frames is not None else round(args.seconds * args.fps)
    errors = []
    if size != args.size:
        errors.append(f"size {size}, expected {args.size}")
    if rate == "0/0" or Fraction(rate) != args.fps:
        errors.append(f"average fps {rate}, expected {args.fps}")
    if frames != expected_frames:
        errors.append(f"frames {frames}, expected {expected_frames}")
    if len(audio) != int(args.audio == "present"):
        errors.append(f"audio streams {len(audio)}, expected {args.audio}")
    if video.get("sample_aspect_ratio") not in ("1:1", None, "N/A"):
        errors.append("non-square pixels")
    if any(float(side.get("rotation", 0)) % 360 for side in video.get("side_data_list", [])):
        errors.append("rotation metadata present")
    for label, stream in [("container", data["format"]), ("picture", video)]:
        duration = float(stream.get("duration", "nan"))
        if not math.isfinite(duration) or abs(duration - args.seconds) > 1 / float(args.fps):
            errors.append(f"{label} duration {duration}, expected {args.seconds} seconds")
    decode = subprocess.run(
        ["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-i", path,
         "-map", f"0:{video['index']}", "-map", "0:a?", "-f", "null", "-"],
        capture_output=True, text=True,
    )
    if decode.returncode or decode.stderr:
        errors.append("decode reported errors")
    report = {
        "size": size, "fps": rate, "frames": frames, "seconds": data["format"].get("duration"),
        "video_codec": video.get("codec_name"), "pixel_format": video.get("pix_fmt"),
        "color_transfer": video.get("color_transfer"), "audio_codecs": [s.get("codec_name") for s in audio],
        "errors": errors,
    }
    print(json.dumps(report, indent=2))
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
