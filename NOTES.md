# NOTES — cat-did-not-knock-mug

Bounty: `u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d`
("The Cat Clearly Did Not Knock Over That Mug"), closes 2026-12-24T09:01Z.
Gate: `/output/entry.png`, whole PNG/JPEG, exactly 1024×1024, ≤1 MiB.
Judge brief order: on-subject → instant story (toppled mug + spill + pose)
→ innocent expression/body language → clean square composition → craft.

Direction for this entry (kept distinct from the other image entry):
photorealistic, eye-level close-up, morning kitchen counter, orange tabby,
one paw raised halfway, deadpan wide-eyed stare into camera, no text.

## Image iterations (3 rounds, each viewed before deciding)

1. **Round 1 — CHOSEN.** Prompt (condensed): photorealistic square,
   eye-level kitchen counter, chubby orange tabby sitting prim beside a
   toppled ceramic mug, dark coffee puddle spreading from the rim, huge
   wide innocent eyes straight into camera, one paw raised halfway
   "wasn't me", warm morning light, no text. Result: gaze perfectly
   level, pupils huge, flat deadpan mouth; paw gesture frozen mid-air;
   mug foreground right with blue interior for contrast; spill puddle
   fully inside frame with droplets leading toward the cat; background
   clean and blurred. Joke reads in under a second.
2. **Round 2 — rejected (close second).** Tighter crop, head tilt, mug
   larger in foreground, spill spreading toward camera. Also strong, but
   the spill is cropped by the bottom edge (messier, less "clean square")
   and the expression is a hair less deadpan than round 1.
3. **Round 3 — rejected.** Glance-away variant: chin raised, looking
   pointedly off to the side, mug on the left. Funny idea, but profile
   eyes read smaller, the cat disengages from the viewer, and the
   background got busy (bread board, kettle, lemons) — weaker on judge
   criteria 3 and 4 than the direct stare.

## Format / compression

Generated 1024×1024. Straight PNG was 1,296,154 bytes — over the 1 MiB
gate. PIL 256-colour quantize (385,001 B) showed visible banding in the
background gradients. Final: ffmpeg `palettegen=max_colors=256` +
`paletteuse=dither=sierra2_4a` → **594,206 bytes**, visually near-identical
to the source at judge viewing size. `entry.png`: PNG, 1024×1024,
594,206 bytes, sha256
`0ebbe1d0593b3d4cec3d36252f50317d68941ddeef9dd81c86ff0df303afc7cb`.

## main.py

Small stdlib-only copier: reads `entry.png` beside itself, validates
magic bytes, walks every chunk checking CRCs, requires IHDR 1024×1024,
IEND present, size ≤1 MiB; writes atomically (temp file + fsync + rename)
to `/output/entry.png` mode 0644; readback hash compared.
`ENTRY_OUTPUT` env override exists only for local verification.
No embedded base64/data URI.

Two-write rule followed: v1 written in full, then rewritten in full with
genuine improvements (chunk/CRC validation replacing trailer sniffing,
atomic write, unused import dropped).

## Local verification

- `python3 -m py_compile main.py` — OK.
- `ENTRY_OUTPUT=/tmp/catmug/out/entry.png python3 main.py` — wrote
  1024×1024 PNG, 594,206 bytes; sha256 of output == sha256 of source;
  PIL `verify()` OK, mode 0644 on output.
- Final image viewed after compression: cat, toppled mug, spill and
  innocent stare all instantly readable; no text/lettering/watermark.

Build-only: no submission, no GitHub repo, no bundle/kit-check.
