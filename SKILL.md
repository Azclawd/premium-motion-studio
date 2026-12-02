---
name: premium-motion-studio
description: Plan, build and quality-gate premium short-form video — motion graphics, product/UI walkthroughs, and AI-generated character footage (clay, stop-motion, illustrated, cinematic) — to a broadcast-polished standard. Runs a short onboarding questionnaire on first use to capture the project's brand, audience, claims, formats and quality bar, then follows a proven pipeline (value test → voiceover-as-clock → footage plan → build → automated QA gate → two eye-check passes → release plan). Use this whenever someone wants launch videos, social reels/TikToks/Shorts, product explainers, motion-graphic ads, AI-video content slates, Remotion/After Effects-style edits, AI clip generation prompts (Higgsfield, Kling, Seedance, Runway, Veo, Sora), or a QA pass on existing videos — even if they only say "make some content for my product" or "why does this video look cheap".
---

# Premium Motion Studio

A studio method for short-form video that sells: fewer, better films; every frame intentional; every claim true; every render gated.

It came out of a real launch campaign (a product UI lane plus an AI clay-character lane, about 15 finished films) and encodes what actually moved quality from "pretty good" to "premium". Each rule below exists because a specific failure slipped through once.

## 0. First run: onboarding (do this before any creative work)

Look for a studio profile in this order: `./studio-profile.md`, `./.studio/studio-profile.md`, `~/.claude/studio-profile.md`.

- **Found:** read it, summarise it to the user in 3–5 lines, and ask only "anything changed for this project?". Then continue.
- **Not found:** run the questionnaire in `references/onboarding.md`. Ask it conversationally, in small batches (use a structured question tool if one is available; otherwise plain chat). Offer the defaults shown so a user can answer "default" and move on. Then write the profile from `assets/studio-profile.template.md` to `./studio-profile.md` and show it back for a yes.

Why this matters: premium output is mostly *decided* before the first frame — the audience, the one feature each film proves, what may be claimed, the end frame, and the bar for "done". Skipping onboarding is the main way this skill degrades into generic content.

The profile is the contract. Every later step reads it. When the user corrects something mid-project, update the profile so the correction survives the session.

## 0a. Setup and dependencies (first run on a machine)

Run `bash scripts/install_deps.sh --check`. If anything required is missing, tell the user what and why, and ask before running `bash scripts/install_deps.sh` (it downloads and installs, prompting per item).

| Dependency | Used for | Installed by |
|---|---|---|
| ffmpeg + ffprobe 6+ (with `blurdetect`) | encoding, finishing, QA gate, sharpen | `install_deps.sh` (Homebrew/apt) |
| Node.js 18+ | Remotion builds | `install_deps.sh` (Homebrew/apt) |
| Python 3.9+ | gate, VO scripts | system |
| Real-ESRGAN ncnn-vulkan (xinntao, v0.2.5.0) | AI upscaling ×2 | `install_deps.sh` → `~/.premium-motion-studio/aitools/esrgan` |
| RIFE ncnn-vulkan (nihui, 20221029) | interpolation to 60 fps | `install_deps.sh` → `~/.premium-motion-studio/aitools/rife` |
| ElevenLabs API key | voiceover + pronunciation check | the user's env file (never ask them to paste it in chat) |
| Companion skills: `remotion-best-practices` (remotion-dev/skills); `text-to-speech`, `speech-to-text`, `sound-effects`, `music` (elevenlabs/skills) | deeper Remotion and audio guidance | `install_deps.sh` (optional, `npx skills add`) |
| AI video/image generator (Higgsfield, Kling, Seedance, Runway, Veo…) | character footage | the user's account; use its MCP/connector if present, else write a prompt pack |

## Bundled scripts
| Script | Does |
|---|---|
| `scripts/install_deps.sh` | check (`--check`) and install every dependency |
| `scripts/gen_vo.py` | VO per line with word timestamps; refuses duplicate line ids; brand respelling |
| `scripts/check_vo.py` | speech-to-text every VO line; flags misheard brand names and drift from the script |
| `scripts/prep_ai.sh` | AI clip → Real-ESRGAN ×2 → RIFE 60 fps → graded 1080×1920 (never `minterpolate`) |
| `scripts/sharpen.sh` | light CAS + unsharp on a soft clip, with a 100 % crop still for halo checks |
| `scripts/finish.sh` | loudness-normalise master, phone copy (CBR, audio copied), contact sheet, QA gate |
| `scripts/qa_gate.py` | the automated gate (footage vs stage/UI frames, `--ui`, `--config`) |

## 1. The pipeline (one film)

1. **Value test (write it down first).** One sentence each: who it is for, the specific moment they have lived, the one feature it proves, the emotion of the payoff, and why it differs from every other film in the set. If you can't fill it in, the film isn't ready. → `references/craft.md` §1–2
2. **Script and voiceover as the clock.** Write 4–7 short lines (hook, build, turn, payoff, plug). Generate VO with word-level timestamps; every cut, caption word, UI action and sound effect is timed from those timestamps. Use `scripts/gen_vo.py`, then `scripts/check_vo.py` to confirm brand pronunciation before building. → `references/pipeline.md` §2
3. **Footage plan.** Decide the lane mix: *feeling* (character/AI/live footage) carries the problem and the relief; *proof* (product UI) carries the feature, legible for at least 2 s. Pick shots from the bank and list any new generations needed; prepare every AI clip with `scripts/prep_ai.sh` (and `scripts/sharpen.sh` if soft). → `references/ai-footage.md`
4. **Build.** Compose in code (Remotion is the reference implementation) or an NLE. Follow the craft rules: product moments on a dedicated product stage, never cards floating over footage; captions in phrase chunks; dissolves that never overlap a card fade; story beats kept on footage. → `references/craft.md` §3–6
5. **Render and gate.** Render, then `scripts/finish.sh` (master + phone copy + contact sheet + `qa_gate.py` on both). A FAIL is fixed in the content, never waved through. → `references/qa.md`
6. **Eye-check twice.** Contact sheet (1 fps) plus stills at every join, every card in/out and every proof state. Anything a viewer could notice by eye is a fail even if the gate passes. The second pass is blind (fresh eyes, or a subagent with only the checklist). → `references/qa.md` §3
7. **Deliver.** Phone copies to the user, file locations, what changed, and what was *not* checked (e.g. "I can't hear audio — watch once with sound").

For a whole campaign, wrap this in the slate process: audit what exists, keep/rework/retire, design new films around one memorable device each, order the release, and plan supporting content. → `references/release.md`

## 2. Non-negotiables (and why each exists)

- **Quality over quantity.** A launch set of 6–8 films that each pass the scorecard beats 20 that don't. Volume can grow later; first impressions don't come back.
- **One film, one device, one feature, one emotion.** A memorable device (an email typed then deleted, a 12-week chart, a 2:00 countdown) is what people remember and share.
- **Proof must be legible.** A feature on screen for under 2 s, or too small to read on a phone, did not happen.
- **UI never floats over footage.** Cards pasted over darkened video read as unintentional. Give the product its own full-frame stage that enters and exits deliberately.
- **Truth in claims.** Claim only what the profile lists as confirmed. Sample figures are labelled "Sample data". No invented testimonials, time-saved numbers, compliance badges or prices unless the profile says they are true.
- **The gate checks the whole film.** Any automated check that silently skips part of the timeline is a bug in the gate, not a pass.
- **Fix the content, not the threshold.** Only change a QA rule when it is measuring the wrong thing, and then write down why in the QA log.
- **Variety by design.** Rotate hook type, opening colour (dark/light), feature family, structure and end frame across the set so the feed never repeats.

## 3. Reference map (read only what the step needs)

| File | Read when |
|---|---|
| `references/onboarding.md` | first run, or the user wants to change standards |
| `references/craft.md` | writing, structuring and building any film |
| `references/ai-footage.md` | generating or selecting AI character/scene footage, or writing prompts for other tools |
| `references/pipeline.md` | VO, rendering, encoding, loudness, file hygiene (Remotion/ffmpeg specifics) |
| `references/qa.md` | before calling anything done; when a check fails |
| `references/release.md` | planning a campaign, running order, supporting content, prompt packs |
| `scripts/*` | see "Bundled scripts" above |
| `assets/studio-profile.template.md` | writing the profile after onboarding |

## 4. How to talk to the user

- Report outcomes plainly: what passed, what failed and how it was fixed, and what you could not verify.
- Show, don't describe: contact sheets and stills for review; phone-sized copies for watching.
- When a choice is genuinely theirs (brand direction, a claim, a big structural change), ask once with a recommendation. Otherwise decide, say what you decided, and keep moving.
