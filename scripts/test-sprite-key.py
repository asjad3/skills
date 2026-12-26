#!/usr/bin/env python3
"""Run the keying script from the game-sprites skill.

Usage: python3 scripts/test-sprite-key.py   (needs Pillow)
"""
import importlib.util, pathlib, re, subprocess, sys, tempfile, unittest

DOC = pathlib.Path(__file__).resolve().parent.parent / "skills/game-sprites/references/sprite-pipeline.md"
BODY = (40, 90, 200)


@unittest.skipUnless(importlib.util.find_spec("PIL"), "needs Pillow")
class Key(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = pathlib.Path(tmp.name)
        (self.dir / "frames").mkdir()
        self.script = re.search(r"```python\n(.*?)```", DOC.read_text(), re.S).group(1)

    def frame(self, background, edge=None):
        from PIL import Image

        im = Image.new("RGB", (64, 64), background)
        if edge:
            im.paste(edge, (19, 9, 41, 51))
        im.paste(BODY, (20, 10, 40, 50))
        im.save(self.dir / "frames/f_0001.png")

    def key(self, colour=None):
        script = self.script
        if colour:  # change only the key colour, as a person would
            script, n = re.subn(r"^key, tol = \(.*?\)", f"key, tol = {colour}", script, flags=re.M)
            self.assertEqual(n, 1)
        (self.dir / "key.py").write_text(script)
        return subprocess.run([sys.executable, "key.py", "frames", "out/walk"], cwd=self.dir,
                              capture_output=True, text=True)

    def assert_only_body_left(self, r):
        from PIL import Image

        self.assertEqual(r.returncode, 0, r.stderr)
        with Image.open(self.dir / "out/walk/frame_00.png") as out:
            self.assertEqual(out.size, (20, 40))
            self.assertEqual(out.getpixel((0, 0)), BODY + (255,))

    def test_magenta_key_creates_the_output_folder(self):
        self.frame((255, 0, 255), edge=(180, 40, 190))
        self.assert_only_body_left(self.key())

    def test_green_key_removes_off_shade_background_and_edges(self):
        self.frame((20, 200, 60), edge=(40, 160, 90))
        self.assert_only_body_left(self.key((0, 255, 0)))

    def test_magenta_key_keeps_a_green_character(self):
        from PIL import Image

        self.frame((255, 0, 255), edge=(30, 180, 60))
        r = self.key()
        self.assertEqual(r.returncode, 0, r.stderr)
        with Image.open(self.dir / "out/walk/frame_00.png") as out:
            self.assertEqual(out.getpixel((0, 0)), (30, 180, 60, 255))

    def test_nothing_to_crop_is_explained(self):
        for name, background in (("no frames", None), ("blank frame", (255, 0, 255))):
            with self.subTest(name):
                if background:
                    from PIL import Image

                    Image.new("RGB", (8, 8), background).save(self.dir / "frames/f_0001.png")
                r = self.key()
                self.assertNotEqual(r.returncode, 0)
                self.assertIn("nothing to crop", r.stderr)


if __name__ == "__main__":
    unittest.main()
