# Craft playbook

## Contents
1. The scorecard (every film must pass it, or it doesn't ship)
2. Story: hook → build → turn → payoff → plug
3. Two lanes: feeling and proof
4. The product stage (how UI enters a footage film)
5. Captions
6. Cuts, dissolves, pacing, sound
7. End frames and CTA
8. Variety across a set
9. Considerate language

---

## 1. The scorecard
| # | Test | Bar |
|---|---|---|
| S1 | Thumb-stop | the first 1 s has a question, a tension or an odd image, and readable text |
| S2 | Felt problem | a specific moment the viewer has lived, not a category ("admin" is a category; "the email you dread sending" is a moment) |
| S3 | Proof | one feature clearly visible and legible for ≥ 2 s |
| S4 | Payoff | one emotion named (relief, pride, knowing, confidence) and shown on a character or the UI |
| S5 | Distinct | differs from every other film in the set on device, feature and payoff |
| S6 | Craft | automated gate PASS + stills + a phone watch |

Write the value test (who / moment / feature / emotion / why different) *before* scripting. A film that can't fill it in gets cut or merged, not polished.

## 2. Story
- **Hook (0–2 s):** a device, not a logo. Examples that worked: a blinking cursor in a dreaded email; a clock starting at 2:00; "Week 1. Score: 18." on an empty chart; a handwritten question in a paper diary.
- **Build:** the problem as a lived moment, usually on footage (the character wincing, the pile of paper).
- **Turn:** the product does the thing — shown, not told.
- **Payoff:** the emotion, held for a beat on a face or a resolved UI state. Reveal the payoff number on the exact spoken word ("Nine." shows 9, not before).
- **Plug:** one CTA, on the end frame only.
- One memorable *device* per film. Devices that recur within a set get boring; rotate them.
- Short VO lines (4–7), calm and specific. Name things the way the audience does.

## 3. Two lanes: feeling and proof
- **Feeling lane** (character, AI or live footage) carries the problem and the relief. It never needs UI to work.
- **Proof lane** (product UI) carries the feature. It must use the real product's colours, type and copy (verify against the codebase or live app) and be legible on a phone.
- Mix them on purpose and vary the ratio per film. Some films are almost all proof (a chart over 12 weeks); others are mostly feeling with one proof beat.
- Story moments the VO names ("Lamp off.") must play on footage, not under a UI card.

## 4. The product stage
Cards floating over darkened footage look pasted on. Instead:
- A full-frame **stage** in the product's own colours (e.g. warm paper/cream) slides up over the footage like a sheet (≈ 20 frames, ease-in-out, rounded top corners, soft shadow), while the footage behind dims.
- Cards sit **flat and centred** on the stage (a very small tilt at most) as one centred block, with their caption below in the brand's ink colour and no scrim.
- A slow continuous push-in (≈ 4–5 % over the stage) keeps held cards alive.
- Consecutive proof beats share one stage; cards swap with a short lift rather than leaving and re-entering.
- The stage holds until its caption's line has been spoken, and every proof state holds ≥ 2 s before the sheet drops.
- Captions belonging to the stage ride up with the sheet and only appear once it is up; they never float over footage while it rises.
- Use ease-in-out for the sheet; a fast-start ease creates a one-frame brightness jump that reads as a flash.
- Optional handmade variant: let a footage element (a felt sheet, a knitted blanket, a door) wipe into the stage.

## 5. Captions
- Burned in, so they work muted. Phrase chunks of ≤ 7 words and ≤ 3 lines; never strand a one- or two-word tail on its own (merge it back).
- Words land on their spoken timestamps, with one emphasised word per line (italic or accent colour).
- On footage: light text on a soft gradient band. On the stage: brand ink, no band.
- Keep captions clear of faces, cards and platform UI safe zones.

## 6. Cuts, dissolves, pacing, sound
- Dissolves of ≈ 18–30 frames with a little soft focus; hard cuts only on a motivated action.
- **A card must be fully gone before a shot dissolve starts, and only fades in after it ends** (overlaps make double images).
- Hold every settled beat ≥ 1.2 s and every proof state ≥ 2 s.
- Slowed AI footage: play at ≥ 0.5× of a 60 fps (interpolated) source so no frame repeats.
- Zoom caps: ≈ 1.3× on 720p sources, ≈ 1.6× on upscaled ones. Beyond that, softness shows.
- Sound: a quiet music bed ducked under the VO; sound effects only for visible actions (a tick on a checkbox, a soft pop on "Paid"); one swell into the payoff; a soft chime on the CTA.

## 7. End frames and CTA
- One or two end-frame designs that alternate across the feed (e.g. A "invite" card, B "typed headline").
- The CTA appears once, on the end frame, spoken and written. Don't add CTAs to post captions unless the campaign requires it.
- Footage runs under the end seam (≥ 18 frames past the seam start) so the transition never shows an empty frame.

## 8. Variety across a set
- No neighbours in the running order share a feature family, structure or payoff.
- Alternate dark and light openers.
- Vary the point of view: the user's side, their client's/customer's side, an owner's view.
- Retire films that overlap and reuse their footage elsewhere.

## 9. Considerate language (people-first, especially in health, care and money)
- Never reduce a person to a diagnosis or a score ("her depression score", "an anxious client"). Prefer neutral, people-first words: "her first check-in", "four points better".
- Don't use a client's or customer's distress as the hook ("after they cried in your room"); describe the situation, not their pain.
- Avoid words that blame or diminish the people the product serves ("no-shows", "chasing", "difficult clients"); prefer "missed sessions", "reminding", "a hard week".
- Avoid words implying the work is dirty or shameful ("keeps it clean"); say what it protects ("stays about the work").
- On-screen product UI may keep the product's real labels (e.g. a measure's official name), but the voiceover and captions stay people-first.
- Read every VO line aloud as if the person it describes were watching.
