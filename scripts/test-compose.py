#!/usr/bin/env python3
"""Run the composing script from the store-screenshots skill.

Usage: python3 scripts/test-compose.py   (needs Pillow 10.1 or newer)
"""
import importlib.util, pathlib, re, shutil, subprocess, sys, tempfile, unittest

DOC = pathlib.Path(__file__).resolve().parent.parent / "skills/store-screenshots/references/compose.md"


@unittest.skipUnless(importlib.util.find_spec("PIL"), "needs Pillow")
class Compose(unittest.TestCase):
    def setUp(self):
        from PIL import Image, ImageFont

        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = pathlib.Path(tmp.name)
        (self.dir / "compose.py").write_text(re.search(r"```python\n(.*?)```", DOC.read_text(), re.S).group(1))
        # Pillow's built-in font, saved as a file so the test does not depend on system fonts
        (self.dir / "font.ttf").write_bytes(ImageFont.load_default(20).path.getvalue())
        Image.new("RGB", (900, 1600), "navy").save(self.dir / "bg.png")
        Image.new("RGB", (1206, 2622), "white").save(self.dir / "screen.png")

    def compose(self, headline):
        out = self.dir / "out.png"
        out.unlink(missing_ok=True)
        r = subprocess.run([sys.executable, "compose.py", "bg.png", "screen.png", headline, "out.png",
                            "1080", "1920", "font.ttf"], cwd=self.dir, capture_output=True, text=True)
        return r, out.exists()

    def test_headline_that_fits_is_composed(self):
        for headline in ("Habits", "Track every habit, every single day"):
            with self.subTest(headline=headline):
                r, written = self.compose(headline)
                self.assertEqual(r.returncode, 0, r.stderr)
                self.assertTrue(written)

    def test_headline_that_would_be_cut_off_is_refused(self):
        long_word = "Personalisierungseinstellungen"
        for headline in (long_word, f"Neue {long_word}", f"{long_word} neu", " ".join(["habit"] * 20)):
            with self.subTest(headline=headline):
                r, written = self.compose(headline)
                self.assertNotEqual(r.returncode, 0)
                self.assertIn("shorten it", r.stderr)
                self.assertFalse(written)


if __name__ == "__main__":
    unittest.main()
