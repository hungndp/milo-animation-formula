#!/usr/bin/env python3
"""Milo Animation Formula — make.fun program/v1 entry.

Writes the scene-locked animation formula for Milo the Orange Cat
and the Rain Lantern to $MAKEFUN_OUTPUT_DIR/entry.txt.

The formula is a studio-handoff text: a verbatim character lock, a prompt
template, a tool chain with settings, a sound/voice lock, and the
scene-by-scene application across five scenes. 896 characters, inside the
competition's 1-1000 character gate.
"""

import os

HEAD = """MILO FORMULA
LOCK (verbatim): Milo, small orange tabby, cream belly, white chest patch, green eyes, pink nose, big head, dark-tipped tail. Seed 4242, 3-view sheet.
TEMPLATE: [LOCK] + [action] + [camera] + [light] + [sound] + [voice] — 3D storybook 16:9 24fps.
TOOLS: Midjourney v6.1, --chaos 5; Runway Gen-3 Alpha 10s, motion 5; Resolve teal/amber + mix.
SOUND: rain -18dB always; hum 180Hz sine -24dB from S2; piano 3-note C-minor motif.
VOICE: ElevenLabs warm narrator, low and slow, all scenes; Milo purrs/meows only, never speaks.
"""

SCENES = """S1 Rainy street: Milo shakes rain off, ducks under awning, wide, blue moonlight.
S2 Puddle lantern: close-up, glow in eyes, hum fades in.
S3 Lantern lit: Milo follows the glow, amber spill, tracking.
S4 Glow spreads: high wide, amber vs blue.
S5 Milo curls by lantern: push-in, rain eases, piano resolves.
QC: frame 1 vs sheet; drift = re-roll. Never edit LOCK."""

TEXT = HEAD + SCENES


GATE_MIN = 1
GATE_MAX = 1000


def entry_text():
    """Return the formula, enforcing the competition's 1-1000 char gate."""
    text = TEXT
    if not GATE_MIN <= len(text) <= GATE_MAX or not text.strip():
        raise ValueError(
            f"formula is {len(text)} chars, outside the {GATE_MIN}-{GATE_MAX} gate"
        )
    return text


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main():
    with open(output_path(), "w", encoding="utf-8") as f:
        f.write(entry_text())


if __name__ == "__main__":
    main()
