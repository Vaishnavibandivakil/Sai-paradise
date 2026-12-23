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
        "eq=brightness=0.055:contrast=1.025:saturation=1.02,"
        "colorbalance=rs=-0.006:gs=0.003:bs=0.014:rm=-0.006:gm=0.002:bm=0.01",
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
