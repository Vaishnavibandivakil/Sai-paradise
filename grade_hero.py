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
        "eq=brightness=0.09:contrast=1.015:saturation=1.12:gamma=1.03,"
        "colorbalance=rs=-0.16:gs=0.022:bs=0.27:"
        "rm=-0.15:gm=0.02:bm=0.25:"
        "rh=-0.095:gh=0.01:bh=0.16",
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
