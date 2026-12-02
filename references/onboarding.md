# Onboarding questionnaire

Goal: in about 5 minutes, capture everything that decides whether output feels premium for *this* project. Ask in batches of 3–5 questions, offer the default in brackets, and accept "default" or "skip". Never ask something the conversation or project files already answer; confirm it instead.

When done, fill `assets/studio-profile.template.md` and save it as `./studio-profile.md`. Show the user the result and ask for a yes.

---

## Batch A — Project and audience
1. What is the product/brand/subject, in one sentence? What does it actually do (list the real, shipped features)?
2. Who is the audience? Be specific (role, country/market, what their day looks like). [one primary audience]
3. What should a viewer *do* after watching? (the single CTA: join a waitlist, sign up, buy, book, follow) Where does it point (URL/handle)?
4. What is the campaign moment? (launch, ongoing, seasonal, a single ad) Any dates or deadlines?

## Batch B — Content type and formats
5. Which lanes do you want? (pick any) [product UI walkthroughs + one character/footage lane]
   - Product/UI motion graphics · AI character footage (clay, stop-motion, 3D, illustrated, cinematic) · live footage you supply · kinetic type · data/chart stories · talking head
6. Platforms and aspect ratios? [9:16 for Reels/TikTok/Shorts; 16:9 only for a website/YouTube hero]
7. Typical length? [15–30 s; hero up to 45 s]
8. How many films in the first set? [6–8 launch films, then supporting content] Quality over quantity is the default; say so if you want volume instead.
9. Voiceover? (yes/no, voice/accent, pace, any words that must be pronounced a specific way, e.g. a brand name) [calm, warm, unhurried; brand pronunciation checked by speech-to-text]
10. Captions? [burned in, phrase chunks of ≤ 7 words, ≤ 3 lines, works muted]

## Batch C — Brand and look
11. Brand assets: logo/wordmark, colours (hex), typefaces, an existing style guide or website to match? Link or path.
12. Three adjectives for the feel, and three it must never feel like. [calm, warm, premium / never: loud, salesy, cluttered]
13. Reference films or accounts you love, and ones you dislike (anti-references).
14. Music and sound: bed style, SFX density, loudness target. [quiet bed; SFX only for visible actions; −14 to −13 LUFS, true peak ≤ −1 dBTP]
15. End frame: how should every film end? [one or two end-frame designs that alternate across the feed]

## Batch D — Truth and guardrails
16. What may be claimed? List features/benefits that are confirmed live. What must *not* be claimed yet (in progress, unconfirmed)?
17. Is this a regulated area? (health, finance, legal, children) Any wording rules, disclaimers or banned phrases?
18. Numbers on screen: may we show sample figures (labelled "Sample data"), only real ones, or none?
19. Post copy rules: anything never to write in captions/descriptions? (e.g. no "subscribe", no hashtags on LinkedIn, no emojis)

## Batch E — Quality bar (the important one)
20. Here are the default standards (show `qa.md` §1–2 briefly). Keep all? Anything to make stricter?
21. Any additional standards of your own? Examples people add: brand-colour accuracy, minimum text size, safe zones for platform UI, no faces cropped, maximum cuts per second, accessibility (contrast, captions), a legal review step.
22. Review process: how many QA passes before something reaches you? [two: one after the build, one blind] Should anyone else (a growth/marketing person, a client) sign off between passes?
23. What counts as a fail? [anything a viewer could notice by eye fails, even if every automated check passes — no "caveat" passes]
24. Deliverables per film? [master + phone-review copy + contact sheet; file naming `brand-film-9x16.mp4`]

## Batch F — Tools and budget
25. What tools are available? (Remotion/After Effects/Premiere/CapCut, ffmpeg, a TTS provider, AI video tools and plan/credits, image models, upscalers) Any trial deadlines?
26. Where should files live? (project folder, a handoff folder for a team)
27. Anything you've been burned by before with AI video or motion graphics? (These become extra QA checks.)

---

## Notes for the interviewer
- Batches A, D and E matter most. If the user is short on time, ask those and default the rest.
- Turn vague answers into checkable rules: "looks premium" → "no UI over footage; every proof ≥ 2 s; no stock-looking transitions".
- Add every "burned before" item (Q27) to the profile's QA additions verbatim.
- Re-run only the changed batch when the user later says "update my standards".
