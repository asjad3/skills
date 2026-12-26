# Compose

The layout of a captioned store screenshot, and a script that composes one with Python and Pillow. Install
nothing without a yes; if Pillow is missing, say so and stop.

## Contents

- Layout
- The script
- Checks

## Layout

- **Headline** near the top of the canvas, centred, 2 to 5 words on at most 2 lines, cap height about 4%
  of the canvas height, in the project's font (a `.ttf` or `.otf` from the repo), otherwise a system bold
  sans. High contrast with the background.
- **Screen** just under the headline, scaled to about 78% of the canvas width (smaller if it would run off the bottom), corners rounded to about 9% of its width,
  a soft shadow, kept clear of the bottom edge.
- **Background** filling the canvas, cropped from the centre, never stretched.
- **Margins** at least 5% of the canvas width on each side.

## The script

```python
# compose.py background.png screen.png "Headline" out.png WIDTH HEIGHT font.ttf
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

bg_path, screen_path, headline, out, W, H, font_path = sys.argv[1:8]
W, H = int(W), int(H)
canvas = ImageOps.fit(Image.open(bg_path).convert("RGB"), (W, H))

# Headline: wrap to at most two lines that fit inside the margins.
font = ImageFont.truetype(font_path, int(H * 0.04))
draw = ImageDraw.Draw(canvas)
words, lines = headline.split(), [""]
for w in words:
    trial = (lines[-1] + " " + w).strip()
    if draw.textlength(trial, font=font) <= W * 0.9 or not lines[-1]:
        lines[-1] = trial
    else:
        lines.append(w)
fits = all(draw.textlength(line, font=font) <= W * 0.9 for line in lines)   # one long word can be too wide
assert len(lines) <= 2 and fits, "headline does not fit on two lines: shorten it"
y = int(H * 0.07)
for line in lines:
    draw.text((W / 2, y), line, font=font, fill="white", anchor="mt")
    y += int(H * 0.055)

# Screen: scale, round the corners, add a shadow, place under the headline.
shot = Image.open(screen_path).convert("RGB")
sw = int(W * 0.78)
sh = int(shot.height * sw / shot.width)
top = y + int(H * 0.03)                      # just under the headline
max_h = H - top - int(H * 0.05)
if sh > max_h:
    sw, sh = int(sw * max_h / sh), max_h
shot = shot.resize((sw, sh), Image.LANCZOS)
mask = Image.new("L", (sw, sh), 0)
ImageDraw.Draw(mask).rounded_rectangle((0, 0, sw, sh), radius=int(sw * 0.09), fill=255)
x = (W - sw) // 2
shadow = Image.new("L", (W, H), 0)
ImageDraw.Draw(shadow).rounded_rectangle((x, top + 20, x + sw, top + sh + 20), radius=int(sw * 0.09), fill=110)
shadow = shadow.filter(ImageFilter.GaussianBlur(30))
canvas.paste(Image.new("RGB", (W, H), "black"), (0, 0), shadow)
canvas.paste(shot, (x, top), mask)

canvas.save(out)  # RGB: no alpha channel, as both stores require
```

The headline colour is white; switch `fill` to a dark brand colour on a light background. Run it once per
screenshot and size.

## Checks

```bash
sips -g pixelWidth -g pixelHeight -g hasAlpha appstore-iphone-01-*.png
```

Width and height must match `references/store-sizes.md` exactly, and `hasAlpha` must be `no`. Look at each
file: the headline is readable at thumbnail size and the screen is not cut off.
