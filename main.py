"""Scene-Locked: The Milo Animation Formula — writes the entry text."""

import os

ENTRY = """MILO LOCK: CAT+LOOK verbatim; vary [ACTION]/[CAM]. PROMPT="[CAT]+[LOOK]+[ACTION]+[CAM]"
CAT="Milo, round orange tabby, cream muzzle/chest/paws, 3 brow stripes, green eyes, teal collar+brass bell, chibi 1:2 head:body, 2D storybook, ink outline" NEG="realistic,3D,extra stripes,blue eyes,no collar"
LOOK="rainy indigo #22304A, wet cobbles, amber #FFB347 lantern key, rim light, 35mm slow push-in"
SOUND: ONE 25s bed, never regenerate: rain -18dB, lantern hum 220Hz -24dB, piano 72bpm C-major, one mew sample (-2st wet), no dialogue, 12f crossfades.
TOOLS: make milo.png; Midjourney --cref milo.png --cw 80 --ar 16:9 --seed 4217; 1 approved still/scene -> Kling/Runway img2vid 5s/24fps/720p motion 3/10 -> Topaz 1080p. N last frame=N+1 first.
SCENES: 1 rainy street, shakes wet paw 2 follows hum to alley lantern 3 taps glass, glow blooms 4 lantern-lit path, rain eases 5 close-up under glow, sleeps.
QC reject if stripes!=3, collar/bell gone, eyes/palette drift, hum drops. H.264 -16LUFS."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
