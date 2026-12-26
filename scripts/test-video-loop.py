#!/usr/bin/env python3
"""Run the loop and seam commands from the video-loops skill on generated clips.

Usage: python3 scripts/test-video-loop.py   (needs ffmpeg and ffprobe)
"""
import pathlib, re, shutil, subprocess, tempfile, unittest

DOC = pathlib.Path(__file__).resolve().parent.parent / "skills/video-loops/references/loop-encode.md"


def block(heading):
    section = DOC.read_text().split(f"\n## {heading}\n", 1)[1]
    return re.search(r"```bash\n(.*?)```", section, re.S).group(1)


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "needs ffmpeg and ffprobe")
class VideoLoop(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = pathlib.Path(tmp.name)

    def run_in_dir(self, *cmd):
        # no stdin, so an ffmpeg overwrite prompt fails instead of waiting for an answer
        return subprocess.run(cmd, cwd=self.dir, check=True, capture_output=True,
                              stdin=subprocess.DEVNULL, timeout=60).stdout

    def clip(self, rate, audio_seconds=None):
        """A 6 second clip whose gray level rises by one each frame, so a jump is easy to see."""
        audio = ["-f", "lavfi", "-i", f"sine=duration={audio_seconds}", "-c:a", "aac"] if audio_seconds else []
        self.run_in_dir("ffmpeg", "-v", "error", "-f", "lavfi", "-i",
                        f"color=black:size=64x64:rate={rate}:duration=6,format=gray,geq=lum='20+N'",
                        *audio, "-c:v", "libx264", "-qp", "0", "-pix_fmt", "yuv420p", "clip.mp4")

    def levels(self, name):
        raw = self.run_in_dir("ffmpeg", "-v", "error", "-i", name, "-f", "rawvideo", "-pix_fmt", "gray", "-")
        return list(raw[::64 * 64])

    def test_loop_is_seamless_whatever_the_audio_length(self):
        for audio_seconds in (None, 6.2, 7):
            with self.subTest(audio_seconds=audio_seconds):
                self.clip(24, audio_seconds)
                self.run_in_dir("bash", "-euo", "pipefail", "-c", block("Make it seamless"))
                v = self.levels("loop-master.mp4")
                self.assertEqual(len(v), 5 * 24)
                # includes the step from the last frame back to the first
                self.assertLessEqual(max(abs(a - b) for a, b in zip(v, v[1:] + v[:1])), 12)
                (self.dir / "clip.mp4").unlink()
                (self.dir / "loop-master.mp4").unlink()

    def test_seam_check_writes_the_last_frame_at_any_frame_rate(self):
        for rate in (16, 24, 30):
            with self.subTest(rate=rate):
                self.clip(rate)
                (self.dir / "clip.mp4").rename(self.dir / "loop-master.mp4")
                self.run_in_dir("bash", "-euo", "pipefail", "-c", block("Check the seam"))
                last = self.levels("seam-last.png")[0]
                self.assertLessEqual(abs(last - self.levels("loop-master.mp4")[-1]), 1)
                (self.dir / "loop-master.mp4").unlink()


if __name__ == "__main__":
    unittest.main()
