# Premium Motion Studio — a Claude skill for short-form video that sells

A skill for Claude (and other agentic LLMs) that plans, builds and quality-gates **premium short-form video**: product/UI walkthroughs, motion graphics, and AI-generated character footage (clay, stop-motion, 3D, illustrated, cinematic).

It packages a method battle-tested on a real product launch — about 15 finished films across a UI lane and an AI clay-character lane — including every rule that was added because something slipped through.

## What you get
- **Onboarding questionnaire.** On first use the agent interviews you (about 5 minutes) about your product, audience, brand, claims, formats and quality bar, and writes a `studio-profile.md` that every later step follows.
- **A pipeline:** value test → voiceover as the clock → footage plan → build → automated QA gate → two eye-check passes → delivery.
- **Craft rules** that make the difference between "AI content" and premium: one memorable device per film, legible proof held ≥ 2 s, a dedicated *product stage* instead of UI pasted over footage, phrase-chunked captions, and dissolve/card timing that never doubles images.
- **AI footage method:** character bible, start-frame → video, a prompt suffix that prevents the common glitches, frame QA, and an upscale/interpolate/sharpen recipe.
- **`scripts/qa_gate.py`:** an ffmpeg-based gate for format, bitrate, loudness, repeated frames, freezes, UI holds, flashes and soft patches. It tells footage frames from product/UI frames, so each is judged by the right rule.
- **Campaign planning:** slate audit, release order, supporting content, and paste-ready prompt packs for external generators.

## Install
**Claude Code:** copy the folder into your skills directory.
```bash
git clone https://github.com/Azclawd/premium-motion-studio ~/.claude/skills/premium-motion-studio
```
**Claude.ai / Claude apps:** zip the folder (or use a packaged `.skill`) and add it under Settings → Capabilities → Skills.

**Other agents:** point the agent at `SKILL.md`; it is plain markdown with progressive references.

Then install the tools it uses (it checks first and asks before each download):
```bash
bash ~/.claude/skills/premium-motion-studio/scripts/install_deps.sh --check   # what's missing
bash ~/.claude/skills/premium-motion-studio/scripts/install_deps.sh           # install it
```
Dependencies: ffmpeg 6+, Node.js 18+ (Remotion), Python 3.9+, Real-ESRGAN ncnn-vulkan and RIFE ncnn-vulkan (AI upscale + 60 fps interpolation, downloaded from their official GitHub releases), an ElevenLabs API key for voiceover, and optional companion skills (`remotion-dev/skills`, `elevenlabs/skills`).

## Use
Just ask: *"Make launch videos for my app"*, *"Plan a content slate for our product"*, *"Why does this reel look cheap?"* or *"QA these renders"*. On the first run the skill onboards you; afterwards it reads your profile.

Run the gate yourself:
```bash
python3 scripts/qa_gate.py out/film-9x16.mp4 out/film-9x16_phone.mp4
python3 scripts/qa_gate.py out/ui-walkthrough.mp4 --ui
python3 scripts/qa_gate.py out/film.mp4 --config my-qa.json   # stricter or looser thresholds
```

## Structure
```
premium-motion-studio/
├── SKILL.md                         # entry point: onboarding, pipeline, non-negotiables
├── references/
│   ├── onboarding.md                # the questionnaire
│   ├── craft.md                     # scorecard, story, lanes, product stage, captions, pacing
│   ├── ai-footage.md                # character bible, prompting, frame QA, clip prep
│   ├── pipeline.md                  # VO-as-clock, rendering, encoding, loudness
│   ├── qa.md                        # automated gate + eye-check checklist + review rhythm
│   └── release.md                   # slate, release order, supporting content
├── scripts/
│   ├── install_deps.sh              # check + install every dependency
│   ├── gen_vo.py / check_vo.py      # voiceover with word timestamps + pronunciation check
│   ├── prep_ai.sh / sharpen.sh      # AI clip upscale, 60 fps interpolation, sharpen
│   ├── finish.sh                    # loudness, phone copy, contact sheet, gate
│   └── qa_gate.py                   # automated QA gate
└── assets/studio-profile.template.md
```

## Philosophy
Fewer, better films. Every frame intentional. Every claim true. Every render gated — and if the gate can't see part of the film, the gate is wrong.

## License
MIT
