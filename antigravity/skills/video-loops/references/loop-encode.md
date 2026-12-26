# Loop and encode

How a generated clip becomes a seamless, small background loop, with commands tested on `ffmpeg` 9.

## Contents

- Make it seamless
- Check the seam
- Encode
- Embed

## Make it seamless

Crossfade the clip's end into its start. With `D` seconds of video (not the file's length, which a longer
audio track stretches) and fade `F` (1 second; 0.5 for a 4-second clip), the loop is `D - F` seconds and its last frame flows into its first:

```bash
D=$(ffprobe -v error -select_streams v:0 -show_entries stream=duration -of csv=p=0 clip.mp4)
F=1
O=$(python3 -c "print(round($D - 2*$F, 3))")
ffmpeg -v error -i clip.mp4 -filter_complex \
  "[0:v]split[a][b];[a]trim=start=$F,setpts=PTS-STARTPTS[main];[b]trim=end=$F,setpts=PTS-STARTPTS[head];[main][head]xfade=transition=fade:duration=$F:offset=$O,format=yuv420p[v]" \
  -map "[v]" -an -c:v libx264 -crf 20 -preset slow loop-master.mp4
```

The clip must have steady motion for this to look right: a fast move in the last second shows as ghosting.

## Check the seam

Compare the last and first frames, and two neighbouring frames from the middle, with SSIM (1.0 is
identical). The seam should score about the same as the neighbours:

```bash
ffmpeg -v error -y -sseof -0.5 -i loop-master.mp4 -update 1 seam-last.png
ffmpeg -v error -y -i loop-master.mp4 -frames:v 1 seam-first.png
ffmpeg -i seam-first.png -i seam-last.png -lavfi ssim -f null - 2>&1 | grep -o "All:[0-9.]*"
```

Look at the two images as well. A clear drop against the neighbours means a jump: try a longer fade.

## Encode

```bash
ffmpeg -v error -i loop-master.mp4 -an -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -movflags +faststart hero-loop.mp4
ffmpeg -v error -i loop-master.mp4 -an -c:v libvpx-vp9 -b:v 0 -crf 34 -row-mt 1 hero-loop.webm
ffmpeg -v error -i loop-master.mp4 -an -vf scale=-2:720 -c:v libx264 -crf 26 -preset slow -pix_fmt yuv420p -movflags +faststart hero-loop-mobile.mp4
ffmpeg -v error -i loop-master.mp4 -frames:v 1 -q:v 3 hero-loop-poster.jpg
```

Too big: raise `-crf` by 2 at a time, or scale the desktop file to 1600 px wide. Colour off: grade with
`-vf eq=brightness=-0.05:saturation=0.9` before encoding and rebuild the poster from the graded file.

## Embed

```html
<video class="hero-video" autoplay muted loop playsinline preload="metadata"
  poster="/media/hero-loop-poster.jpg" aria-hidden="true">
  <source src="/media/hero-loop-mobile.mp4" type="video/mp4" media="(max-width: 768px)">
  <source src="/media/hero-loop.webm" type="video/webm">
  <source src="/media/hero-loop.mp4" type="video/mp4">
</video>
```

```css
@media (prefers-reduced-motion: reduce) {
  .hero-video { display: none; }
  .hero { background: url("/media/hero-loop-poster.jpg") center / cover; }
}
```

- `muted` and `playsinline` are needed for autoplay on phones. `aria-hidden` because it is decoration.
- Browsers ignore `media` on `<source>` in some cases; if the project already switches media by screen size
  in code, do it that way instead.
- In React or Next.js, write the same tag in JSX (`autoPlay`, `playsInline`, `muted`) and keep the
  project's existing hero component.
