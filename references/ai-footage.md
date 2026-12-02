# AI footage: generating, selecting, preparing

## 1. Lock the character first (the bible)
Before any scene, generate and approve:
- a turnaround sheet (front, three-quarter, side, back),
- an expression sheet (worried, tired, thinking, relieved, warm smile, laughing),
- a full-body neutral pose,
- the main set with no character,
- a props sheet.
Every later generation passes the approved turnaround (and one original still) as references. Record the approved job/asset IDs in the profile.

## 2. Start frame → video
Generate a still start frame per scene (image model, target aspect, high resolution), approve it, then animate it (image-to-video, 5–6 s, no audio). Make two takes per shot. This keeps face, wardrobe and room consistent far better than text-to-video.

## 3. The shared prompt suffix
Append to every prompt, adapting the description to your character and style:
> Handmade felt and clay stop-motion animation, the same character as the reference: [hair, glasses, clothing, skin tone]. Soft film grain, shallow depth of field, gentle camera move. No text, no letters, no numbers, no logos. Any laptop or phone screen faces away from the camera. Laptop in natural proportions. Hands never touch the face or glasses. No festive decorations unless asked.

Why each clause: models invent gibberish text on screens and papers; screens facing the camera produce fake UI; hands near glasses fuse into them; laptops grow over-tall lids; seasonal decor dates the footage.

## 4. Shot types that pay off
- **Story beats:** the problem moment, the turn, the relief (6 s each).
- **Bridge shots:** the character looks at a laptop or phone (screen away), nods and relaxes. These motivate the cut to the product stage.
- **The other side:** the customer/client receiving the benefit (reading a phone on a bus, on a sofa).
- **Loops:** single-object beats (a stack shrinks, a leaf grows, an envelope files itself) for silent loop posts.
- **Plates and transitions:** paper rain, a felt sheet wipe, a knit rising — handmade transitions.
- **Hooks:** odd, specific first frames (an extreme close-up, a letterbox flap, a clock at 9 pm).

## 5. Frame QA for every clip (before use)
Check 3–4 frames per clip, then go frame by frame wherever it will be used:
- face, hair, glasses and clothing on model; skin tone consistent with the bible;
- no readable or gibberish text; screens face away;
- hands and props don't fuse or morph; doors and objects don't change state;
- continuity across shots (coat colour, lamp position, desk layout);
- no rejected takes (log them so nobody reuses them).
Record a verdict per clip: PASS / FIX (usable window or crop) / FAIL, with the source time window.

## 6. Preparing clips for the edit
Use `scripts/prep_ai.sh <src> <out> [start_s] [speed]` (upscale + interpolate + grade) and `scripts/sharpen.sh` for soft clips.
- Upscale (e.g. Real-ESRGAN ×2) and interpolate to 60 fps (e.g. RIFE) so slow playback never repeats frames.
- Apply a light sharpen (`cas` + mild `unsharp`) to soft clips, checked at full size for halos.
- Replace shallow-focus or soft shots rather than over-sharpening them.
- Keep the originals; prepared clips live in their own folder with a suffix (e.g. `_s` for sharpened).

## 7. Prompt packs for a chat-based generator
When generation must happen in another app (e.g. an unlimited trial that only works in a chat client), write a paste-ready pack:
- Block 0: settings, given once (model, aspect, resolution, references, the suffix, and "give me a table of code | job ID | URL after each block").
- Blocks 1…n in priority order (shots that unlock the most films first), each shot with a code.
- A closing instruction for bringing results home (download, log, QA, build).
State the deadline at the top.
