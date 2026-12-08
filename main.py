"""Milo Animation Formula — v2 entrypoint.

Writes the scene-locked Milo formula (DRAFT-v5.txt, 894 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic: the output is a fixed
string, byte-identical on every run. Gate: 1-1000 chars UTF-8.
"""

import os
import sys


FORMULA = """LOCK (verbatim): Milo, small orange tabby, dense fur, dark stripes, cream belly, white chest, green eyes, pink nose, round ears, big head 1/3 body, dark-tip tail. Seed 4242.
TEMPLATE: [LOCK]+[action]+[camera]+[light]+[sound]+[voice], 24fps.
TOOLS: Midjourney v6.1 --ar 16:9 --v 6.1 --chaos 5; Runway Gen-3 Alpha 1st-frame, motion 5; Resolve teal/amber.
SOUND: Udio C-minor motif; Mix: rain -18dB, hum 180Hz -24dB S2+, piano -12dB, master -6dB.
VOICE: ElevenLabs narrator low/slow -14dB; Milo purrs/meows.
S1: [LOCK] shakes off rain, under awning, 24mm, blue moon, rain -18dB, V:low.
S2: [LOCK] at lantern, 50mm CU, glow in eyes, hum -24dB, V:low.
S3: [LOCK] follows glow, 35mm track L-R, amber spill, hum -24dB, V:low.
S4: [LOCK] in glow, high wide, amber/blue, hum -24dB, V:low.
S5: [LOCK] curls by lantern, push-in slow, rain eases, piano resolves, V:low.
QC: frame 1 vs LOCK; drift=re-roll.
"""


def resolve_output_dir() -> str:
    """Output dir from the environment, falling back to ./output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "output")


def main() -> int:
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = FORMULA.encode("utf-8")
    if not 1 <= len(FORMULA) <= 1000:
        raise SystemExit(f"formula {len(FORMULA)} chars outside 1-1000 gate")
    # Determinism guard: the formula is a fixed literal; any accidental
    # edit that changes its length is caught here before writing.
    if len(FORMULA) != 894:
        raise SystemExit(f"formula changed: {len(FORMULA)} chars, expected 894")
    with open(path, "wb") as f:
        f.write(data)
    print(f"wrote {path} ({len(data)} bytes, {len(FORMULA)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
