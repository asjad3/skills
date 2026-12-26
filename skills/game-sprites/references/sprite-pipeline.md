# Sprite pipeline

How generated images and clips become engine-ready sprites, sheets and tiles on this machine.

## Contents

- Frame counts
- Frames from a clip
- Keying, trimming and anchoring
- Packing a sheet
- Seamless tiles
- Engine notes
- Problems and fixes

## Frame counts

| Action | Frames | fps | Loops |
|---|---|---|---|
| Idle | 4 to 6 | 6 to 8 | yes |
| Walk | 8 | 10 to 12 | yes |
| Run | 6 to 8 | 12 to 14 | yes |
| Jump | 4 to 6 | 10 | no |
| Attack | 4 to 6 | 12 | no |
| Hurt, death | 3 to 6 | 8 to 10 | no |

Pixel art uses the low end. A looping action drops its last frame if it repeats the first.

## Frames from a clip

```bash
mkdir -p frames && ffmpeg -v error -i walk.mp4 -fps_mode passthrough frames/f_%04d.png
ls frames | wc -l
```

Pick N frames evenly, always keeping the first. For a loop, pick from one full cycle: find the frame that
looks most like the first (the pose repeats) and choose evenly between them.

## Keying, trimming and anchoring

Key out the flat background colour, then crop every frame to the same box so the character does not jitter.
With Python and Pillow:

```python
# key.py <frames folder> <output folder>
from PIL import Image
import sys, glob, os

key, tol = (255, 0, 255), 60          # key colour (green: (0, 255, 0)) and tolerance

def keyed(r, g, b):
    near = abs(r-key[0]) + abs(g-key[1]) + abs(b-key[2]) < tol
    # edge and off-shade pixels: the key's channels well above the others
    if key == (255, 0, 255):
        spill = min(r, b) - g > 50 and min(r, b) > 110
    else:
        spill = key == (0, 255, 0) and min(g - r, g - b) > 50
    return near or spill

paths = sorted(glob.glob(sys.argv[1] + "/*.png"))
frames = []
for p in paths:
    im = Image.open(p).convert("RGBA")
    im.putdata([(r, g, b, 0 if keyed(r, g, b) else a) for r, g, b, a in im.getdata()])
    frames.append(im)
boxes = [f.getbbox() for f in frames if f.getbbox()]
assert boxes, "nothing to crop: no PNG files in the folder, or keying removed every pixel"
os.makedirs(sys.argv[2], exist_ok=True)
box = (min(b[0] for b in boxes), min(b[1] for b in boxes),
       max(b[2] for b in boxes), max(b[3] for b in boxes))   # one box for all frames
for i, f in enumerate(frames):
    f.crop(box).save(f"{sys.argv[2]}/frame_{i:02d}.png")
```

The shared box keeps the feet on the same line (bottom anchor) and the body centred. The `spill` test
removes the pink edge pixels a magenta key leaves, or the green ones when `key` is (0, 255, 0).
Look at the result on a checkerboard at 4x or more: if a fringe remains, raise `tol`, or run
`remove_background` on that one image (a generation: ask). Purple or pink parts of the character are why
the key colour must not appear in it.

## Packing a sheet

Scale each frame to the cell size (pixel art: `Image.NEAREST`; painted art: `Image.LANCZOS`), keeping the
aspect ratio and bottom-centre position inside the cell. Lay frames in a grid, left to right, top to
bottom, no more than 8 columns, the sheet at most 4096 px on a side. Name it
`<asset>_<action>_<frames>f_<w>x<h>.png`, for example `knight_walk_8f_64x64.png`.

## Seamless tiles

Check the seam: shift the tile by half its width and height and look at the cross in the middle.

```bash
ffmpeg -v error -i tile.png -vf "scroll=hpos=0.5:vpos=0.5" -frames:v 1 tile_offset.png
```

If the seam shows, blend it: with Pillow, mirror-blend a band of about 10% across each edge, or paint the
cross out by hand. Then check again by tiling 3 × 3 (`ffmpeg -loop 1 -i tile.png -vf tile=3x3 -frames:v 1 tile_3x3.png`)
and look for repeats and lines. Scale to the
project's tile size last.

## Engine notes

- **Godot:** a sheet goes in `res://` with `AnimatedSprite2D` + `SpriteFrames`, or `Sprite2D` with `hframes`
  and `vframes`. Turn on Nearest filter for pixel art.
- **Unity:** import as Sprite (2D), Sprite Mode Multiple, slice by cell size; Filter Mode Point for pixel art.
- **Phaser:** `this.load.spritesheet(key, url, { frameWidth, frameHeight })`, then `anims.create` with the
  frame range and fps.
- Write a small JSON beside each sheet when the engine has no slicer: frame size, count, fps and loop.

## Problems and fixes

| Problem | Cause | Fix |
|---|---|---|
| The character changes between poses | The sheet was not passed as `image_url`, or the style paragraph changed | Pass the sheet every time, paste the paragraph unchanged |
| Frames jitter in the game | Each frame cropped to its own box | Crop all frames to one shared box |
| The character walks out of frame | The clip prompt let it move | Add "stays in place, treadmill walk, camera locked" |
| Pink or green fringe | Key colour close to the character | Pick the other key colour, or raise the tolerance |
| Blurry pixel art | Smooth scaling | Scale down last, with nearest-neighbour |
| Visible lines in tiled ground | Seam not fixed | Offset check, blend, check 3 × 3 |
