#!/usr/bin/env python3
"""Voiceover generator: one ElevenLabs line per id, with word-level timestamps (VO is the clock).

usage:
  python3 gen_vo.py script.json out_dir [film ...]     generate all films, or only the named ones

script.json:
  {
    "_respell": {"Novaly": "Nova-ly"},          # optional: TTS spellings for brand names
    "launch_film": [["lf01", "First line."], ["lf02", "Second line."]],
    "portal_film": [["pf01", "..."]]
  }
Line ids must be unique across ALL films: a reused id silently overwrites another film's audio
and timings. This script refuses to run if any id repeats.

writes: out_dir/<id>.mp3 and out_dir/meta.json  {id: {text, words: [[word, start_s, end_s]], dur}}
env: ELEVENLABS_API_KEY (required; load it from your project's env file),
     VOICE_ID (default: the ElevenLabs premade voice "Lily"), VO_MODEL (default eleven_multilingual_v2),
     VO_SPEED (default 0.94), VO_STABILITY (0.62), VO_STYLE (0.12)
"""
import base64, json, os, pathlib, sys, urllib.request

if len(sys.argv) < 3:
    print(__doc__); sys.exit(2)
KEY = os.environ.get("ELEVENLABS_API_KEY") or sys.exit("ELEVENLABS_API_KEY is not set")
VOICE = os.environ.get("VOICE_ID", "pFZP5JQG7iQjIQuC4Bku")
script = json.load(open(sys.argv[1]))
out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
only = sys.argv[3:] or None
respell = script.get("_respell", {})
films = {k: v for k, v in script.items() if not k.startswith("_")}

ids = [lid for lines in films.values() for lid, _ in lines]
dup = sorted({i for i in ids if ids.count(i) > 1})
if dup:
    sys.exit(f"duplicate line ids in {sys.argv[1]}: {dup}")


def spoken(t):
    for a, b in respell.items():
        t = t.replace(a, b).replace(a.lower(), b)
    return t


meta = {}
for film, lines in films.items():
    if only and film not in only:
        continue
    prev = None
    for lid, text in lines:
        body = {"text": spoken(text), "model_id": os.environ.get("VO_MODEL", "eleven_multilingual_v2"),
                "voice_settings": {"stability": float(os.environ.get("VO_STABILITY", "0.62")), "similarity_boost": 0.8,
                                   "style": float(os.environ.get("VO_STYLE", "0.12")), "use_speaker_boost": True,
                                   "speed": float(os.environ.get("VO_SPEED", "0.94"))}}
        if prev:
            body["previous_text"] = spoken(prev)  # keeps intonation continuous across lines
        req = urllib.request.Request(
            f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}/with-timestamps?output_format=mp3_44100_128",
            data=json.dumps(body).encode(), headers={"xi-api-key": KEY, "Content-Type": "application/json"})
        d = json.load(urllib.request.urlopen(req))
        (out / f"{lid}.mp3").write_bytes(base64.b64decode(d["audio_base64"]))
        a = d["alignment"]; words = []; cur = ""; st = None; last_e = 0.0
        for ch, s, e in zip(a["characters"], a["character_start_times_seconds"], a["character_end_times_seconds"]):
            if ch == " ":
                if cur:
                    words.append([cur, st, last_e]); cur = ""
                continue
            if not cur:
                st = s
            cur += ch; last_e = e
        if cur:
            words.append([cur, st, last_e])
        meta[lid] = {"text": text, "words": words, "dur": a["character_end_times_seconds"][-1]}
        prev = text
        print(lid, round(meta[lid]["dur"], 2), text)

mf = out / "meta.json"
old = json.load(open(mf)) if mf.exists() else {}
old.update(meta)
json.dump(old, open(mf, "w"), indent=1)
print(f"{len(meta)} lines -> {out}  (now run check_vo.py)")
