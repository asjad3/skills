# Audio formats

Which file format, sample rate and loudness each kind of project expects, and the `ffmpeg` commands that
get a generated file there. Match what the project already uses first: if its other sounds are 44.1 kHz
OGG, so are the new ones.

## Contents

- Format by project
- Loudness
- Commands
- Checks

## Format by project

| Project | Format | Notes |
|---|---|---|
| Web page or web app | MP3 (128 to 192 kbps) or OGG Opus; M4A/AAC for Safari-first sites | One format is enough today; keep files small |
| iOS / macOS app | M4A (AAC) or CAF; WAV for very short UI sounds | `AVAudioPlayer` and `AudioServices` play these |
| Android app | OGG (Vorbis or Opus) or M4A; files in `res/raw/` with lowercase names | Names: `[a-z0-9_]` only |
| Godot | OGG Vorbis for music, voice and loops; WAV for short effects | |
| Unity | WAV or OGG source files; Unity compresses on import | |
| Phaser / web game | OGG plus M4A (or MP3) for older Safari | |
| Video edit | WAV 48 kHz, 24-bit | Video runs at 48 kHz |

Default when nothing says otherwise: 44.1 kHz, mono for voice and UI sounds, stereo for ambience.

## Loudness

Measure integrated loudness in LUFS and true peak in dBTP, not peak dBFS alone.

| Use | Target | True peak |
|---|---|---|
| Voice for an app, game or web | -16 LUFS | -1 dBTP |
| Broadcast (when asked) | -23 LUFS | -1 dBTP |
| UI clicks and short effects | peak about -6 dBFS; balance by ear against each other | -1 dBTP |
| Ambience bed under other sound | about 10 dB below the voice, around -26 LUFS | -3 dBTP |

Keep voice above effects, and effects above music, in the mix.

## Commands

Measure:

```bash
ffmpeg -hide_banner -i in.mp3 -af loudnorm=print_format=summary -f null - 2>&1 | grep -E "Input (Integrated|True Peak)"
```

Generated files can come out quiet, so always level first, then trim: trimming a quiet file cuts the sound
itself.

**Voice** (normalise, then trim silence at both ends; pauses inside the take stay):

```bash
ffmpeg -v error -i in.mp3 -af "loudnorm=I=-16:TP=-1:LRA=11,silenceremove=start_periods=1:start_threshold=-50dB:detection=peak,areverse,silenceremove=start_periods=1:start_threshold=-50dB:detection=peak,areverse" -ar 44100 -ac 1 -c:a libmp3lame -b:a 160k out.mp3
```

**One-shot effects** (raise the peak to -6 dBFS, trim only the start so it fires instantly, fade the tail
instead of cutting it):

```bash
P=$(ffmpeg -hide_banner -i in.mp3 -af volumedetect -f null - 2>&1 | sed -n 's/.*max_volume: \(-*[0-9.]*\) dB/\1/p')
G=$(python3 -c "print(round(-6 - ($P), 1))")
ffmpeg -v error -i in.mp3 -af "volume=${G}dB,silenceremove=start_periods=1:start_threshold=-60dB:detection=peak,areverse,afade=t=in:d=0.02,areverse" -ar 44100 -ac 1 -c:a libmp3lame -b:a 160k ui_tap_01.mp3
```

**Loops** (one fixed gain for the whole file, to the ambience target, with no trimming and no fades).
Do not run `loudnorm` as the filter here: it changes the gain over time, so the end no longer matches the
start and the loop jumps each time it repeats.

```bash
M=$(ffmpeg -hide_banner -i in.mp3 -af loudnorm=print_format=summary -f null - 2>&1 | awk '/Input Integrated/{i=$3} /Input True Peak/{p=$4} END{print i, p}')
G=$(python3 -c "i, p = map(float, '$M'.split()); print(round(min(-26 - i, -3 - p), 1))")
ffmpeg -v error -i in.mp3 -af "volume=${G}dB" -ar 44100 -c:a libmp3lame -b:a 160k amb_loop.mp3
```

Other encoders: OGG Vorbis `-c:a libvorbis -q:a 5`, Opus `-c:a libopus -b:a 96k`, AAC `-c:a aac -b:a 160k`
(`.m4a`), WAV `-c:a pcm_s16le`. Many `ffmpeg` builds lack `libvorbis` ("Unknown encoder"): then use Opus
where the project plays it, or WAV or MP3 for engines that only read Vorbis (Godot), and say so; never
switch to the experimental built-in `vorbis` encoder.

Seamless loop check: play it looped (`ffplay -loop 0 loop.ogg`) or join it to itself and listen at the join
(`ffmpeg -i loop.ogg -filter_complex "[0][0]concat=n=2:v=0:a=1" twice.wav`).

## Checks

```bash
ffprobe -v error -show_entries format=duration:stream=codec_name,sample_rate,channels -of default=nw=1 out.mp3
```

Check the codec, sample rate, channels and duration, then measure loudness again. You cannot listen: say
the files were checked by measurement only, and ask the user to listen before shipping.
