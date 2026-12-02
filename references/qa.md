# Quality assurance

Two layers: an automated gate that runs on every render, and two eye-check passes. Both must pass. The profile can make any threshold stricter and add checks; loosening one needs a written reason in the QA log.

## 1. Automated gate (`scripts/qa_gate.py`)
| Check | Default bar | Catches |
|---|---|---|
| format | 1080×1920 @ 30 (per profile) | wrong export settings |
| bitrate | master ≥ 10 Mbps, phone copy ≥ 7 Mbps | blocky gradients, banding after platform re-compression |
| loudness | −15 to −13 LUFS, true peak ≤ −1 dBTP | quiet or clipping films |
| repeated frames | ≤ 4 % of footage frames | slowed clips stuttering |
| freeze | footage still ≤ 0.6 s | dead clips, clip run-outs |
| UI hold | stage/UI still ≤ 1.5 s | product cards sitting dead |
| flash / grey frame | one-frame luma jump ≤ 45 | flashes, empty frames at seams, fast-start eases |
| soft patches | each footage second's blur ≤ 1.35 × the footage median and ≤ 11.5 | soft AI shots, bad dissolves |

How it classifies frames: frames whose top edge is cream/bright are product-stage/UI frames; the rest are footage. The end card is the final bright run that lasts to the end of the file. Pure UI films use `--ui`. Override thresholds with `--config qa.json`.

Lesson learned: an earlier gate took the *first* bright run as the end card, so in films with a product stage it stopped checking at the first stage — five flaws were hiding behind that. If a check covers less than the whole timeline, fix the check.

## 2. Eye-check checklist (pass 1 after the build, pass 2 blind)
Contact sheet at 1 fps, plus stills at every join, every card in/out and every proof state:
- [ ] Hook readable in the first second
- [ ] Each proof legible on a phone, held ≥ 2 s, matching the real product
- [ ] Payoff number revealed on its spoken word, not before
- [ ] No double images at dissolves (no card fading during a shot dissolve)
- [ ] No caption over a face or a card, or floating while a stage moves
- [ ] Captions ≤ 3 lines, no stranded words, emphasis on the right word
- [ ] No AI glitches (text, hands, faces, morphs, continuity)
- [ ] Story beats named in the VO visible on footage
- [ ] No empty or grey frame at seams; end frame clean
- [ ] Claims match the profile; sample figures labelled
- [ ] Voiceover and captions use considerate, people-first language (craft.md §9)
- [ ] Profile additions and burned-before checks
- [ ] Watched once on a phone with sound (if you can't hear audio, say so)

A by-eye issue is a fail even with a gate PASS. "It passes with a caveat" is not a pass.

## 3. Review rhythm
1. Build → gate → pass 1 (fix everything found).
2. Optional handshake with a marketing/growth reviewer; apply their notes.
3. Pass 2, blind (fresh eyes, or a subagent given only this checklist and the stills).
4. Only then deliver, and tell the user what was checked and what was not.

## 4. QA log
Keep a dated log of each threshold change, each new check, and the failure that caused it. It is how the standard improves instead of drifting.
