#!/usr/bin/env python3
"""Premium Motion Studio — automated video QA gate.

usage:
  python3 qa_gate.py film.mp4 [more.mp4 ...] [--ui] [--config qa.json] [--phone]

  --ui       pure product/motion-graphics film: every frame is judged by the UI-hold rule
  --config   JSON with threshold overrides (same keys as STANDARDS below)
  --phone    treat files as phone-review copies (also automatic when "phone" is in the filename)

Needs ffmpeg + ffprobe on PATH (or set FFMPEG / FFPROBE). Exit code 0 = all files PASS.

How frames are classified: frames whose top 80 px are bright/cream are product-stage / UI frames;
everything else is footage. The end card is the final bright run that lasts to the end of the file.
Footage gets the strict motion rules (repeats, freezes, softness); stage/UI frames get the hold rule.
"""
import json, os, re, subprocess, sys, statistics, pathlib

FF = os.environ.get("FFMPEG", "ffmpeg")
FP = os.environ.get("FFPROBE", "ffprobe")
STANDARDS = {
    "width": 1080, "height": 1920, "fps": 30,   # set width/height to 0 to skip the format check
    "master_kbps_min": 10000,                    # master video bitrate
    "phone_kbps_min": 7000,                      # phone-review copy video bitrate
    "lufs": [-15.0, -13.0], "true_peak_max": -1.0,
    "repeat_ratio_max": 0.04,                    # share of near-identical consecutive footage frames
    "freeze_max_s": 0.6,                         # longest still stretch of footage
    "ui_hold_max_s": 1.5,                        # longest still stretch on a stage / UI frame
    "flash_jump_max": 45,                        # max one-frame jump in average luma
    "soft_spike_ratio": 1.35,                    # a footage second's blur vs the footage median
    "ui_blur_ceiling": 5.8,                      # seconds below this are crisp UI, excluded from the median
    "blur_abs_max": 11.5,                        # any footage second above this is soft
    "bright_edge": 215,                          # top-edge luma above this = stage / UI / end card
    "still_ydif": 0.15,                          # frame difference below this = "no visible change"
    "end_card_s": 3.0,                           # end-card length assumed when it can't be detected
}


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def probe(f):
    out = run([FP, "-v", "error", "-select_streams", "v:0", "-show_entries",
               "stream=width,height,r_frame_rate,bit_rate:format=duration", "-of", "json", f]).stdout
    d = json.loads(out); s = d["streams"][0]
    num, den = s["r_frame_rate"].split("/")
    return int(s["width"]), int(s["height"]), round(int(num) / int(den)), int(s.get("bit_rate", 0)) // 1000, float(d["format"]["duration"])


def stats(f, crop=None):
    vf = (f"crop={crop}," if crop else "") + "signalstats,metadata=print:file=-"
    p = run([FF, "-v", "error", "-i", f, "-vf", vf, "-f", "null", "-"])
    yavg = [float(x) for x in re.findall(r"YAVG=([0-9.]+)", p.stdout)]
    ydif = [float(x) for x in re.findall(r"YDIF=([0-9.]+)", p.stdout)]
    return yavg, ydif


def blur_per_second(f, fps):
    p = run([FF, "-v", "error", "-i", f, "-vf",
             "blurdetect=block_width=32:block_height=32,metadata=print:key=lavfi.blur:file=-", "-f", "null", "-"])
    b = [float(x) for x in re.findall(r"lavfi.blur=([0-9.]+)", p.stdout)]
    return [statistics.mean(b[i:i + fps]) for i in range(0, len(b), fps) if b[i:i + fps]]


def loudness(f):
    p = run([FF, "-nostats", "-i", f, "-af", "ebur128=peak=true", "-f", "null", "-"])
    i = re.findall(r"I:\s+(-?[0-9.]+) LUFS", p.stderr)
    tp = re.findall(r"Peak:\s+(-?[0-9.]+) dBFS", p.stderr)
    return (float(i[-1]) if i else -99.0), (float(tp[-1]) if tp else 0.0)


def longest_still(ix, ydif, thr):
    run_, best, prev = 0, 0, -2
    for i in ix:
        still = ydif[i] < thr
        run_ = (run_ + 1 if i == prev + 1 else 1) if still else 0
        best = max(best, run_); prev = i
    return best


def check(f, S, ui_only=False, phone_flag=False):
    rows = []
    w, h, fps, kbps, dur = probe(f)
    phone = phone_flag or "phone" in pathlib.Path(f).name.lower()
    if S["width"] and S["height"]:
        rows.append(("format", w == S["width"] and h == S["height"] and fps == S["fps"], f"{w}x{h} @{fps}"))
    need = S["phone_kbps_min"] if phone else S["master_kbps_min"]
    rows.append(("bitrate", kbps >= need, f"{kbps} kbps (min {need})"))
    I, tp = loudness(f)
    lo, hi = S["lufs"]
    rows.append(("loudness", lo <= I <= hi and tp <= S["true_peak_max"], f"{I} LUFS, TP {tp}"))

    yavg, ydif = stats(f)
    edge, _ = stats(f, "iw:80:0:0")
    n = min(len(yavg), len(ydif), len(edge))
    bright = [edge[i] > S["bright_edge"] for i in range(n)]
    end = n
    while end > 0 and bright[end - 1]:
        end -= 1
    note = ""
    if n - end < fps:  # no bright end card: judge the whole film
        end = n
    elif n - end > 0.4 * n:  # bright edges almost everywhere (a UI film): the end card can't be told apart
        end = n - int(S["end_card_s"] * fps)
        note = f" (end card not detectable; last {S['end_card_s']}s exempt)"
    thr = S["still_ydif"]
    foot = [i for i in range(1, end) if not bright[i] and not ui_only]
    stage = [i for i in range(1, end) if bright[i] or ui_only]

    rep = sum(1 for i in foot if ydif[i] < thr) / max(1, len(foot))
    rows.append(("repeated frames", rep <= S["repeat_ratio_max"], f"{rep:.1%} of {len(foot)} footage frames"))
    lf = longest_still(foot, ydif, thr)
    rows.append(("freeze", lf / fps <= S["freeze_max_s"], f"longest {lf / fps:.2f}s"))
    ls = longest_still(stage, ydif, thr)
    rows.append(("UI hold", ls / fps <= S["ui_hold_max_s"], f"longest still {ls / fps:.2f}s on {len(stage)} stage/UI frames{note}"))

    jumps = [(i, abs(yavg[i] - yavg[i - 1])) for i in range(1, max(2, end - 2))]
    worst = max(jumps, key=lambda x: x[1]) if jumps else (0, 0)
    rows.append(("flash / grey frame", worst[1] <= S["flash_jump_max"], f"max luma jump {worst[1]:.0f} at {worst[0] / fps:.2f}s"))

    bl = blur_per_second(f, fps)[: max(1, end // fps)]
    fs = set(foot)
    foot_sec = [i for i in range(len(bl)) if sum(1 for j in range(i * fps, (i + 1) * fps) if j in fs) >= fps // 2]
    ref = [bl[i] for i in foot_sec if bl[i] >= S["ui_blur_ceiling"]] or [bl[i] for i in foot_sec] or [0]
    med = statistics.median(ref)
    soft = [i for i in foot_sec if bl[i] > med * S["soft_spike_ratio"] or bl[i] > S["blur_abs_max"]]
    rows.append(("soft patches", not soft, f"footage median blur {med:.2f}; soft at {soft} s" if soft else f"footage median blur {med:.2f}"))

    ok = all(r[1] for r in rows)
    print(f"\n## {pathlib.Path(f).name}  ({dur:.1f}s)  {'PASS' if ok else 'FAIL'}")
    for name, good, note in rows:
        print(f"  {'ok  ' if good else 'FAIL'}  {name:20s} {note}")
    sys.stdout.flush()
    return ok


if __name__ == "__main__":
    args = sys.argv[1:]
    S = dict(STANDARDS)
    if "--config" in args:
        i = args.index("--config"); S.update(json.load(open(args[i + 1]))); args = args[:i] + args[i + 2:]
    ui = "--ui" in args
    ph = "--phone" in args
    files = [a for a in args if a not in ("--ui", "--phone")]
    if not files:
        print(__doc__); sys.exit(2)
    sys.exit(0 if all([check(a, S, ui, ph) for a in files]) else 1)
