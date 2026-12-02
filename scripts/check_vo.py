#!/usr/bin/env python3
"""Pronunciation / script check for generated VO: speech-to-text every line and compare.

usage:
  python3 check_vo.py script.json out_dir [id ...]

Flags a line when a brand name (the keys of "_respell" in script.json, or BRANDS="A,B") is missing
from the transcript, or when the transcript differs a lot from the script text.
env: ELEVENLABS_API_KEY (uses the scribe_v1 speech-to-text model)
"""
import difflib, json, os, re, sys, urllib.request, uuid

if len(sys.argv) < 3:
    print(__doc__); sys.exit(2)
KEY = os.environ.get("ELEVENLABS_API_KEY") or sys.exit("ELEVENLABS_API_KEY is not set")
script = json.load(open(sys.argv[1])); out = sys.argv[2]; only = set(sys.argv[3:])
brands = [b for b in os.environ.get("BRANDS", "").split(",") if b] or list(script.get("_respell", {}).keys())
lines = {lid: t for k, v in script.items() if not k.startswith("_") for lid, t in v}


def stt(path):
    b = uuid.uuid4().hex
    data = (f"--{b}\r\nContent-Disposition: form-data; name=\"model_id\"\r\n\r\nscribe_v1\r\n"
            f"--{b}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"a.mp3\"\r\nContent-Type: audio/mpeg\r\n\r\n").encode()
    data += open(path, "rb").read() + f"\r\n--{b}--\r\n".encode()
    req = urllib.request.Request("https://api.elevenlabs.io/v1/speech-to-text", data=data,
                                 headers={"xi-api-key": KEY, "Content-Type": f"multipart/form-data; boundary={b}"})
    return json.load(urllib.request.urlopen(req)).get("text", "")


NUM = {w: str(i) for i, w in enumerate("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty".split())}
norm = lambda s: " ".join(NUM.get(w, w) for w in re.sub(r"[^a-z0-9 ]", " ", s.lower()).split())  # "fifteen" == "15"
bad = 0
for lid, text in lines.items():
    if only and lid not in only:
        continue
    p = os.path.join(out, f"{lid}.mp3")
    if not os.path.exists(p):
        continue
    heard = stt(p)
    squashed = heard.lower().replace("-", "").replace(" ", "")
    issues = [f"brand '{b}' not heard" for b in brands if b.lower() in text.lower() and b.lower() not in squashed]
    sim = difflib.SequenceMatcher(None, norm(text), norm(heard)).ratio()
    if sim < 0.8:
        issues.append(f"transcript differs ({sim:.0%})")
    bad += bool(issues)
    print(f"{'FLAG' if issues else 'ok  '} {lid}: {heard}" + (f"   <- {'; '.join(issues)}" if issues else ""))
sys.exit(1 if bad else 0)
