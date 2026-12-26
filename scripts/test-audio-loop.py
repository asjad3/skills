#!/usr/bin/env python3
"""Run the ambience loop command from audio-formats.md and check the loop still joins cleanly.

Usage: python3 scripts/test-audio-loop.py   (needs ffmpeg)
"""
import pathlib, re, subprocess, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent


def ffmpeg(cwd, *args):
    return subprocess.run(["ffmpeg", "-hide_banner", "-y", *args], cwd=cwd, check=True,
                          capture_output=True, text=True).stderr


def mean_volume(cwd, name, start):
    log = ffmpeg(cwd, "-ss", str(start), "-t", "0.5", "-i", name, "-af", "volumedetect", "-f", "null", "-")
    return float(re.search(r"mean_volume: (\S+) dB", log)[1])


def check(doc, volume):
    block = re.search(r"\*\*Loops\*\*.*?```bash\n(.*?)```", doc.read_text(), re.S)
    assert block, f"{doc}: no loop command"
    with tempfile.TemporaryDirectory() as tmp:
        # A 10 s bed that swells in the middle and ends as quietly as it starts.
        ffmpeg(tmp, "-f", "lavfi", "-i", f"anoisesrc=r=44100:d=10:c=pink:a={volume}:seed=1", "-af",
               "volume='0.15+0.85*pow(sin(PI*t/10),2)':eval=frame", "-b:a", "192k", "in.mp3")
        subprocess.run(["bash", "-euo", "pipefail", "-c", block[1]], cwd=tmp, check=True)
        # A fixed gain keeps the level difference between the two ends the same as in the source.
        source, loop = (mean_volume(tmp, f, 0) - mean_volume(tmp, f, 9.5) for f in ("in.mp3", "amb_loop.mp3"))
        assert abs(loop - source) < 0.5, f"{doc}: the two ends drifted {abs(loop - source):.1f} dB apart"
        info = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=sample_rate", "-of",
                               "csv=p=0", "amb_loop.mp3"], cwd=tmp, check=True, capture_output=True, text=True)
        assert info.stdout.strip() == "44100", f"{doc}: sample rate {info.stdout.strip()}"
        log = ffmpeg(tmp, "-i", "amb_loop.mp3", "-af", "loudnorm=print_format=summary", "-f", "null", "-")
        loudness = float(re.search(r"Input Integrated:\s+(\S+)", log)[1])
        peak = float(re.search(r"Input True Peak:\s+(\S+)", log)[1])
        # On target, or quieter only because the peak limit came first.
        assert peak <= -2.5 and (abs(loudness + 26) < 1 or (loudness < -26 and peak > -4)), \
            f"{doc}: {loudness} LUFS, {peak} dBTP"


for base in ("skills", "antigravity/skills"):
    for skill in ("sfx", "voiceover"):
        for volume in (0.05, 0.8):
            check(ROOT / base / skill / "references/audio-formats.md", volume)
print("ambience loop command: ok")
