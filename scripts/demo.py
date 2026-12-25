"""Render a six-second original motion exercise with a generated sound effect."""
import shutil
import subprocess
import sys
from pathlib import Path


def main():
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        raise SystemExit("Install FFmpeg and ffprobe first.")
    output = Path("studio-demo.mp4")
    if output.exists():
        raise SystemExit("studio-demo.mp4 already exists. Run the demo in a new directory.")
    # The circle moves up and returns. The sound marks its return at frame 90.
    picture = (
        "color=c=0x182D3D:s=360x640:r=30:d=6,"
        "format=rgb24,geq="
        "r='if(lt(hypot(X-180,Y-320+166.6667*sin(PI*T/3)),60),246,24)':"
        "g='if(lt(hypot(X-180,Y-320+166.6667*sin(PI*T/3)),60),181,45)':"
        "b='if(lt(hypot(X-180,Y-320+166.6667*sin(PI*T/3)),60),90,61)',"
        "scale=1080:1920:flags=lanczos,format=yuv420p"
    )
    effect = "anoisesrc=color=pink:seed=7:amplitude=0.12:duration=0.15:sample_rate=48000"
    subprocess.run([
        "ffmpeg", "-n", "-v", "error", "-f", "lavfi", "-i", picture,
        "-f", "lavfi", "-i", effect, "-af", "afade=t=out:st=0:d=0.15,adelay=3000:all=1,apad=whole_dur=6",
        "-c:v", "libx264", "-preset", "fast", "-c:a", "aac", "-t", "6", str(output),
    ], check=True)
    subprocess.run([sys.executable, str(Path(__file__).with_name("check_export.py")),
                    str(output), "--seconds", "6", "--frames", "180", "--audio", "present"], check=True)


if __name__ == "__main__":
    main()
