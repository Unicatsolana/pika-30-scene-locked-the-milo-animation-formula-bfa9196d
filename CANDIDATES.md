# Candidates — Scene-Locked: The Milo Animation Formula

Gate: one UTF-8 text, 1–1000 characters. Rubric rows (0–2 each, adapted from
technique O-2): S = on-story scene-by-scene fit, C = character lock,
A = sound lock, W = concrete workflow/settings, V = visual quality,
E = economy/followability. Keep ≥9/12.

## C1 — Lock-card generic (score 8: S1 C2 A1 W1 V1 E2)
Paste this card into every prompt: "Milo, round orange tabby, cream muzzle,
green eyes, teal collar with brass bell, 2D storybook." Scenes: rainy street,
alley, lantern found, glow spreads, sleep. Keep the same seed and style prompt
throughout; add gentle piano and rain sounds in editing. Reject shots where
Milo looks different.

## C2 — One-seed minimal (score 7: S1 C1 A1 W1 V1 E2)
Use one seed (4217) and one character description for all five scenes of Milo
and the Rain Lantern: street, alley, tap, glow, sleep. Same model, same aspect
ratio, same rain-and-piano track under everything. Never change the seed.

## C3 — Storyboard-first (score 10: S2 C2 A1 W2 V2 E1)
Draw 5 storyboard frames first (rainy street / alley / tap / lit path / sleep),
approve them as stills, then animate each with image-to-video, 5s, 24fps.
Character block verbatim in every prompt: round orange tabby, 3 brow stripes,
green eyes, teal collar+brass bell, chibi 1:2. Indigo night, amber lantern
key light. One rain+piano bed under all scenes; lantern hum rises at scene 3.

## C4 — Audio-first (score 9: S1 C1 A2 W2 V1 E2)
Build the soundtrack before any image: 25s rain loop at -18dB, 220Hz lantern
hum at -24dB swelling in scene 3, felt piano 72bpm, one recorded mew reused.
Cut five 5s scenes to the bed: street, alley, tap on the hum swell, lit path,
sleep. Same Milo description pasted into every prompt; indigo/amber palette.

## C5 — LoRA training (score 9: S1 C2 A1 W2 V1 E2)
Train a Milo LoRA on 20 approved stills (trigger "milo_cat", 1500 steps,
lr 1e-4), then generate each scene with the trigger + fixed style block.
Animate approved stills img2vid 5s/24fps. Add one rain/hum/piano bed in post.
Scenes: street, alley, tap, glow, sleep.

## C6 — Frame-chain (score 10: S2 C2 A1 W2 V2 E1)
Chain the film: scene N's last frame is scene N+1's first frame, so Milo,
palette and rain can never jump. Five 5s img2vid shots (street, alley, tap,
lit path, sleep), motion 3/10, verbatim cat block (round orange tabby, cream
muzzle/paws, 3 brow stripes, green eyes, teal collar+brass bell), indigo
#22304A vs amber #FFB347, one unbroken rain+hum+piano bed, 12f crossfades.

## C7 — Palette bible (score 8: S1 C1 A1 W1 V2 E2)
Colour script locks the look: indigo #22304A rain, slate cobbles, amber
#FFB347 lantern as the only warm source, growing scene by scene until it fills
the final close-up. Same Milo block and seed every scene; rain and a soft hum
under a sparse piano. Five scenes: street, alley, tap, path, sleep.

## C8 — Negative-prompt heavy (score 8: S1 C2 A0 W1 V1 E2)
Positive: "Milo, round orange tabby, cream chest, 3 brow stripes, green eyes,
teal collar+brass bell, 2D storybook, rainy indigo street, amber lantern."
Negative: "realistic, 3D, extra stripes, blue eyes, no collar, long legs,
extra cats, text, watermark." Reuse verbatim for street/alley/tap/path/sleep;
add rain and piano in edit.

## C9 — Veo native audio (score 9: S2 C1 A2 W2 V1 E1)
Generate in Veo with audio on: prompt each 5s scene with the same cat block
plus "rain ambience, soft lantern hum, gentle piano, no dialogue" so sound is
born locked. Street, alley, tap, lit path, sleep; 16:9, same seed, extend
from previous clip's last frame. Fix drift by regenerating, never by editing
the cat block.

## C10 — ComfyUI graph (score 10: S1 C2 A1 W2 V2 E2)
ComfyUI: SDXL + IP-Adapter (milo.png, weight 0.8) + ControlNet depth 0.6,
CFG 7, 30 steps, seed 4217, 1344x768 stills for street/alley/tap/path/sleep;
AnimateDiff 24fps img2vid, motion LoRA 0.5. Verbatim cat+look blocks, indigo/
amber palette. One rain/hum/piano bed mixed at -16 LUFS in post.

## C11 — Shot-list only (score 7: S2 C1 A1 W0 V1 E2)
1. Wide: Milo shakes a wet paw on a rainy street. 2. Tracking: follows a hum
to an alley lantern. 3. Close: taps the glass, glow blooms. 4. Wide: lantern
lights his path, rain eases. 5. Close-up: sleeps in the glow. Keep Milo's
design, the rain and the hum identical in every shot.

## C12 — Turnaround sheet (score 9: S1 C2 A1 W2 V1 E2)
First make a turnaround sheet (front/side/back, expressions) of Milo: round
orange tabby, cream muzzle/chest/paws, 3 brow stripes, green eyes, teal
collar+brass bell. Feed it as character reference (--cref, --cw 80) for all
five scenes, animate approved stills, lay one rain/hum/piano bed underneath.

## C13 — QC-checklist heavy (score 9: S1 C2 A2 W1 V1 E2)
Generate freely, judge ruthlessly. Reject any shot where brow stripes ≠3,
collar/bell missing, eyes not green, palette leaves indigo/amber, rain or
220Hz hum drops, or Milo's proportions stretch. Five scenes street→sleep,
same prompt block, same seed, one 25s rain/hum/piano bed, export -16 LUFS.

## C14 — Director's template (score 10: S2 C2 A1 W2 V2 E1)
Template: [CAT verbatim]+[LOOK verbatim]+[ACTION]+[CAM]. CAT: round orange
tabby, cream muzzle/chest/paws, 3 brow stripes, green eyes, teal collar+brass
bell, chibi 1:2, 2D storybook. LOOK: indigo rain, wet cobbles, amber lantern
key, 35mm push-in. Stills first (--cref milo.png --cw 80 --seed 4217), then
img2vid 5s/24fps. Scenes: street, alley, tap, path, sleep. Rain+hum bed.

## Winner — polished combination of C3+C6+C10+C13+C14 (score 11: S2 C2 A2 W2 V2 E1)
Economy loses one point for dense abbreviations; every other row is maxed:
scene-by-scene arc, verbatim cat block + negative + reference + QC stripe
count, single never-regenerated sound bed with levels, named tools with
parameters and a still-approval gate, hex palette + lens + frame-chaining.

MILO LOCK: CAT+LOOK verbatim; vary [ACTION]/[CAM]. PROMPT="[CAT]+[LOOK]+[ACTION]+[CAM]"
CAT="Milo, round orange tabby, cream muzzle/chest/paws, 3 brow stripes, green eyes, teal collar+brass bell, chibi 1:2 head:body, 2D storybook, ink outline" NEG="realistic,3D,extra stripes,blue eyes,no collar"
LOOK="rainy indigo #22304A, wet cobbles, amber #FFB347 lantern key, rim light, 35mm slow push-in"
SOUND: ONE 25s bed, never regenerate: rain -18dB, lantern hum 220Hz -24dB, piano 72bpm C-major, one mew sample (-2st wet), no dialogue, 12f crossfades.
TOOLS: make milo.png; Midjourney --cref milo.png --cw 80 --ar 16:9 --seed 4217; 1 approved still/scene -> Kling/Runway img2vid 5s/24fps/720p motion 3/10 -> Topaz 1080p. N last frame=N+1 first.
SCENES: 1 rainy street, shakes wet paw 2 follows hum to alley lantern 3 taps glass, glow blooms 4 lantern-lit path, rain eases 5 close-up under glow, sleeps.
QC reject if stripes!=3, collar/bell gone, eyes/palette drift, hum drops. H.264 -16LUFS.
