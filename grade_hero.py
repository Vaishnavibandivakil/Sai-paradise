"""Grade the original Runway hero without changing its subjects or motion."""

from pathlib import Path
import subprocess

source = Path("source/media/sai-machinery-hero-original.mp4")
output = Path("dist/sai-assets/sai-machinery-hero.mp4")

if not source.is_file():
    raise SystemExit(f"Missing original hero: {source}")

subprocess.run(
    [
        "/usr/local/bin/ffmpeg",
        "-y",
        "-loglevel",
        "error",
        "-i",
        str(source),
        "-vf",
        "eq=brightness=0.06:contrast=1.02:saturation=1.04,"
        "colorbalance=rs=-0.09:gs=0.008:bs=0.16:"
        "rm=-0.08:gm=0.005:bm=0.14:"
        "rh=-0.045:gh=0.002:bh=0.07",
        "-c:v",
        "libx264",
        "-crf",
        "18",
        "-preset",
        "medium",
        "-pix_fmt",
        "yuv420p",
        "-c:a",
        "copy",
        str(output),
    ],
    check=True,
)
print(f"Graded hero video: {output}")
