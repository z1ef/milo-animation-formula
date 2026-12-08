#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula (condensed entry).

A deterministic program (Python stdlib only) that prints the judged
formula for "Milo the Orange Cat and the Rain Lantern" to stdout and
writes the identical text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

The sealed scorer only accepts entry.txt as UTF-8 text of 1 to 1000
characters, so this formula is condensed to 970 characters: one locked
character sheet, one prompt template, the tool chain with exact
settings, all 8 scenes, the sound lock, and the workflow with its drift
rule. The expanded human-readable version lives in FORMULA.md; the
gate reads only entry.txt.

Fixed text: same output on every run, no network, no randomness, no
timestamps.
"""

import os

FORMULA = """Milo the Orange Cat and the Rain Lantern, 8x5s=40s. Last frame N=first frame N+1.
CHAR (verbatim): 'Milo, orange tabby, green eyes #58B368, fur #E8862E, stripes #C96A1B, royal-blue scarf #2E6FB7, Pixar 3D.' Lantern: 'paper lantern, gold #FFB347, ember #FF8C1A.'
PROMPT: [CHAR]+[ACTION]+[SETTING]+[LIGHT]+[CAMERA]+[STYLE]+[NEG]; NEG bans extra limbs, text, watermark, blue eyes, wrong scarf.
TOOLS: Midjourney --ar 16:9 --seed 424242 ref@0.65; Runway Gen-4 5s 24fps motion 4/10 same seed; ElevenLabs 'milo-narrator-v3' -8% 0.95x; Resolve 19 LUT +.02/-.03/+.05/1.12.
SCENES: S1 street unlit wide 6500K; S2 rain puddle; S3 look up ember10%; S4 reach ember30% static; S5 flicker50% 2Hz orbit; S6 ignition crane 6500K>3200K; S7 kitten+dog 3200K; S8 asleep.
SOUND: rain -18dB; piano 72BPM C -20>-14dB; meow_01 -9dB; hum -21dB S3+; master -14 LUFS; same voice+files.
FLOW: sheet>still>video>voice>grade+mix>check locks. DRIFT: fail>regen motion 3/10, same seed/sheet/voice/LUT."""


def main():
    # Guard: the gate accepts only UTF-8 text of 1 to 1000 characters.
    # Fail loudly here instead of shipping an entry the scorer refuses.
    assert FORMULA, "formula is empty"
    assert FORMULA.strip(), "formula is whitespace only"
    FORMULA.encode("ascii")
    assert 1 <= len(FORMULA) <= 1000, f"formula is {len(FORMULA)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    # The grader reads /output as another user: the file must be readable
    # by everyone (0644), not just its owner.
    os.chmod(out_path, 0o644)
    print(FORMULA, end="")


if __name__ == "__main__":
    main()
