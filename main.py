#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the formula to /output/entry.txt. The entry is a fixed, authored
text: a prompt template, workflow, toolchain + settings, and a
scene-by-scene application to "Milo the Orange Cat and the Rain Lantern".
997 characters, UTF-8, within the competition gate (1-1000 characters).
"""

import os

ENTRY = (
    "MILO FORMULA \u2014 scene-locked.\n"
    "CHARACTER LOCK (paste verbatim in every prompt): Milo, small orange "
    "tabby, ginger fur, darker stripes, cream belly, big amber eyes, pink "
    "nose, rounded ears, Pixar-style 3D fur. Seed 7, same reference frame.\n"
    "SCENES (1 screenshot moment each; camera STATIC per shot):\n"
    "1 Rain street: Milo alone, grey-blue rain, puddles, wide.\n"
    "2 First drops: close-up, ears flatten, rain on whiskers.\n"
    "3 Lantern: warm amber glow in a window; Milo sees.\n"
    "4 Carry: Milo nudges the paper lantern; glow spreads.\n"
    "5 Home: lantern lit on windowsill, Milo asleep.\n"
    "SOUND: rain -18dB always; footsteps synced; ONE chime at scene-4 "
    "reveal; hum 220Hz scenes 3-5; no licensed music; same 4-note C-major "
    "piano phrase every scene.\n"
    "WORKFLOW: storyboard 5 shots, lock reference frame, generate 720x1280 "
    "24fps seed 7, check frame 0.5s before cuts, grade blue-grey rain to "
    "warm lantern anchor, QC per scene.\n"
    "TOOLS: image-to-video seed 7 cfg 7 24fps, FFmpeg concat+loudnorm, "
    "Resolve shadows +4 warm highlights."
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside gate"
    assert text.strip(), "entry must not be only whitespace"
    text.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
