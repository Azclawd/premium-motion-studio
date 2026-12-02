# Technical pipeline (Remotion + ffmpeg reference)

## 1. Project hygiene
- One data-driven film engine beats one bespoke file per film: a spec per film (lines, shots, proof beats, captions, sfx), plus shared components for the stage, captions and end frames.
- Type-check the whole project (unfiltered) before any batch render; one syntax error fails the batch.
- Back up the previous version of any film before overwriting it (`_previous/<date>/`). The user may prefer the old one.

## 2. Voiceover as the clock
Scripts: `scripts/gen_vo.py script.json out_dir` then `scripts/check_vo.py script.json out_dir`.
- Generate VO per line with word-level timestamps (e.g. ElevenLabs `with-timestamps`). Store `{text, words: [[word, start, end]], dur}` per line id.
- **Line ids must be unique across every film in the project.** A reused id silently overwrites another film's audio and timings; add a duplicate check to the generator.
- Respell brand names for TTS (e.g. "Nova-ly" for "Novaly") and verify with speech-to-text after generating.
- Lay lines end to end with chosen gaps, and derive every timing from `lineStart + wordStart`.
- Lengthen a gap rather than cut a proof hold short.

## 3. Rendering and encoding
Script: `scripts/finish.sh raw.mp4 out_dir name [--ui] [--cbr 12000]`.
- Masters: 1080×1920 @ 30 fps, H.264, video ≥ 10 Mbps, AAC ≥ 256 kbps.
  - Footage-heavy films reach this at crf ≈ 10.
  - Flat UI/stage films compress far below it at any crf. Render a lossless/ProRes intermediate and encode at constant bitrate (`-b:v`, `-minrate` and `-maxrate` equal, `-x264-params nal-hrd=cbr`), or use a target bitrate.
- Loudness: normalise to about −13 LUFS integrated, true peak ≤ −1.5 dBTP (`loudnorm`). Re-check after every re-encode, because AAC can push peaks back over.
- Phone-review copy: ≥ 7 Mbps CBR, sized under the delivery channel's file limit; copy the master's audio stream to keep the true peak safe.
- Make a contact sheet per render: 1–3 fps tiles with timestamps.

## 4. Useful ffmpeg snippets
```bash
# contact sheet, 1 fps
ffmpeg -i film.mp4 -vf "fps=1,scale=150:-1,tile=13x6:padding=3" -frames:v 1 sheet.jpg
# frames N..M as a strip (inspect a join)
ffmpeg -i film.mp4 -vf "select='between(n,620,634)',scale=150:-1,tile=15x1" -fps_mode passthrough -frames:v 1 strip.jpg
# loudness
ffmpeg -i film.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:"
```
