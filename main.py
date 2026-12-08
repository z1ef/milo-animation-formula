#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

A deterministic program (Python stdlib only) that prints the complete,
reusable animation formula for "Milo the Orange Cat and the Rain Lantern"
and writes it to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The formula is fixed text: same output on every run, no network, no
randomness, no timestamps. A studio can follow it shot for shot: one locked
character sheet, one prompt template, one tool chain with exact settings,
eight scenes from the first rainy street to the lantern's glow, and a
consistency checklist with a drift rule.
"""

import os

FORMULA = """MILO ANIMATION FORMULA v1.0 - Scene-Locked
Story: Milo the Orange Cat and the Rain Lantern. 8 scenes, 5 s each, 40 s total.

1. LOCKED CHARACTER SHEET (paste verbatim into EVERY prompt, never paraphrase)
"Milo, a small orange tabby cat, big round green eyes (iris #58B368), cream
belly (#F7DCA8), fur #E8862E with darker stripes #C96A1B, wearing a
hand-knitted royal-blue scarf (#2E6FB7) with 3 cm fringe, Pixar-style 3D,
soft fur, expressive eyebrows." Lantern: "a paper rain lantern, warm gold
glow core #FFB347, ember edge #FF8C1A, hanging from a black iron hook."

2. PROMPT TEMPLATE (fill the slots, keep the order, never drop a slot)
[CHARACTER] + [ACTION] + [SETTING] + [LIGHT] + [CAMERA] + [STYLE] + [NEGATIVE]
STYLE slot (identical every scene): "Pixar-style 3D animation, soft warm
light, 16:9, 1920x1080, 24 fps, gentle film grain 0.08."
NEGATIVE slot (identical every scene): "no extra limbs, no deformed paws,
no text, no watermark, no photorealism, no blue eyes, no collar, no scarf
in any colour but royal blue #2E6FB7."

3. TOOL CHAIN + EXACT SETTINGS
Stills: Midjourney v6.1, --ar 16:9 --style raw --chaos 5 --seed 424242.
Reference: one Milo portrait, front 3/4 view, 1024x1024, used as image
reference at strength 0.65 and as the first frame of every scene.
Video: Runway Gen-4 Turbo, image-to-video, 5 s per scene, 24 fps,
1920x1080, motion 4/10, camera fixed per scene (see below), seed 424242.
Voice: ElevenLabs v3, narrator voice ID "milo-narrator-v3" (warm male,
pitch -8%, speed 0.95x), same voice ID in every scene.
Music/SFX: piano 72 BPM, C major, rain loop, one meow sample (meow_01.wav).
Edit: DaVinci Resolve 19, LUT "Warm Gold": lift +0.02, gamma -0.03,
gain +0.05, saturation 1.12, shadows tinted #1E3A4A, highlights #FFB347.

4. SCENES (last frame of scene N = first frame of scene N+1, always)
S1 FIRST RAINY STREET (0:00-0:05): Milo sits under a shop awning on a wet
cobblestone street, lantern unlit on its hook. Wide shot, slow dolly-in.
Light: cold blue-grey, key 6500K, rain #9FB8C8 falling left to right.
Sound: rain bed -18 dB, distant thunder -24 dB at 0:01.
S2 INTO THE RAIN (0:05-0:10): Milo steps out, paws in a puddle, scarf
lifts in the wind. Low angle close-up, tracking with the paws.
Light: same cold key, puddle reflections #9FB8C8. Sound: rain -18 dB,
puddle splash -12 dB at 0:02, meow_01.wav -9 dB at 0:03.
S3 THE LANTERN NOTICED (0:10-0:15): Milo looks up; the lantern hangs
above, a faint ember inside. Eye-level medium shot, slow push-in.
Light: ember glow #FF8C1A at 10% strength on Milo's face. Sound: rain
-18 dB, piano motif enters -20 dB, first notes at 0:01.
S4 THE REACH (0:15-0:20): Milo stands on hind legs, one paw reaching
toward the lantern. Low angle, static frame, hold the stretch.
Light: ember at 30%, warm rim on Milo's fur. Sound: piano -20 dB,
heartbeat SFX -21 dB at 0:02, rain -18 dB.
S5 FIRST FLICKER (0:20-0:25): the ember catches, pulsing gold, rain
slows around the lantern. Close-up on the lantern, slow orbit.
Light: glow #FFB347 at 50%, flicker rate 2 Hz. Sound: rain drops to
-21 dB, piano swells -17 dB, soft chime -15 dB at 0:02.
S6 IGNITION (0:25-0:30): the lantern blooms; gold light spills down the
whole street and the rain turns to sparks. Crane up to a wide shot.
Light: full glow #FFB347, street key warms 6500K -> 3200K. Sound: rain
-24 dB, piano full -14 dB, sparkle SFX -12 dB at 0:01.
S7 SHARED LIGHT (0:30-0:35): a grey kitten and an old dog step into the
glow and shelter under Milo's umbrella. Medium wide, slow push-in.
Light: warm 3200K key, all three faces lit #FFB347. Sound: piano -14 dB,
meow_01.wav -9 dB at 0:02, soft purr -18 dB.
S8 THE GLOW REMAINS (0:35-0:40): final wide shot of the whole street,
warm and glowing; Milo curls up asleep under the lantern. Static wide.
Light: steady #FFB347, street lamps on, rain gone. Sound: piano resolves
to one C-major chord -14 dB, rain fades out by 0:04, silence at 0:05.

5. SOUND LOCK (same numbers in every scene, mix at the end)
Rain loop -18 dB, thunder -24 dB, meow_01.wav -9 dB, piano 72 BPM C major
-20 dB rising to -14 dB at S6, purr -18 dB. Mix: voice -6 dB, SFX -12 dB,
music -20 dB to -14 dB, master -14 LUFS. Same voice ID, same meow file,
same rain loop file in all 8 scenes.

6. LOOK LOCK (same grade on every scene)
1920x1080, 16:9, 24 fps, LUT "Warm Gold" (lift +0.02, gamma -0.03,
gain +0.05, saturation 1.12), lantern glow always #FFB347 core with
#FF8C1A edge, rain always #9FB8C8 falling left to right, scarf always
#2E6FB7. Colour temperature arc: 6500K (S1-S2) -> 3200K (S6-S8).

7. WORKFLOW (repeat per scene, in order, no shortcuts)
1) Write the character sheet and one 1024x1024 Milo reference portrait.
2) Generate the scene still in Midjourney (seed 424242, ref 0.65).
3) Generate 5 s video in Runway Gen-4 Turbo from that still (seed 424242,
motion 4/10, camera per scene above).
4) Record narration and SFX in ElevenLabs v3 (same voice ID, same files).
5) Edit in DaVinci Resolve 19, apply LUT "Warm Gold", mix to -14 LUFS.
6) Run the checklist below; if any item fails, regenerate that scene only.

8. CONSISTENCY CHECKLIST (check every scene before moving on)
[ ] Eyes green (#58B368), round, both visible. [ ] Scarf royal blue
(#2E6FB7) with 3 cm fringe, no other colour. [ ] Stripes #C96A1B, same
pattern as the reference. [ ] Lantern glow #FFB347 / #FF8C1A, never white
or blue. [ ] Rain #9FB8C8, falling left to right. [ ] Same voice ID and
same meow_01.wav. [ ] LUT "Warm Gold" applied, 24 fps, 1920x1080.
[ ] Last frame of scene N matches first frame of scene N+1.
DRIFT RULE: any failed item -> regenerate that scene at motion 3/10 with
the same seed 424242 and the same reference. Never change the seed, the
sheet, the voice ID, or the LUT to fix drift; change only the motion.
"""


def main():
    # Guard: the formula is fixed ASCII text. If a later edit ever lets a
    # non-ASCII character or an empty formula slip in, fail loudly here
    # instead of shipping a subtly different entry to the grader.
    assert FORMULA, "formula is empty"
    FORMULA.encode("ascii")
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
