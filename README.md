# Milo Animation Formula

[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/hungndp/milo-animation-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/hungndp/milo-animation-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

Entry for the make.fun competition **Scene-Locked: The Milo Animation Formula**
(`u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d`).

## What it is

A studio-handoff formula for AI animation video of **Milo the Orange Cat and the
Rain Lantern** — a prompt template, a verbatim character lock, a tool chain with
settings, a sound/voice lock, and the scene-by-scene application across five
scenes, from the first rainy street to the lantern's glow.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Writes the 896-character formula to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(UTF-8, inside the competition's 1–1000 character gate). Deterministic:
repeat runs produce byte-identical output.

## The formula

```
MILO FORMULA
LOCK (verbatim): Milo, small orange tabby, cream belly, white chest patch, green eyes, pink nose, big head, dark-tipped tail. Seed 4242, 3-view sheet.
TEMPLATE: [LOCK] + [action] + [camera] + [light] + [sound] + [voice] — 3D storybook 16:9 24fps.
TOOLS: Midjourney v6.1, --chaos 5; Runway Gen-3 Alpha 10s, motion 5; Resolve teal/amber + mix.
SOUND: rain -18dB always; hum 180Hz sine -24dB from S2; piano 3-note C-minor motif.
VOICE: ElevenLabs warm narrator, low and slow, all scenes; Milo purrs/meows only, never speaks.
S1 Rainy street: Milo shakes rain off, ducks under awning, wide, blue moonlight.
S2 Puddle lantern: close-up, glow in eyes, hum fades in.
S3 Lantern lit: Milo follows the glow, amber spill, tracking.
S4 Glow spreads: high wide, amber vs blue.
S5 Milo curls by lantern: push-in, rain eases, piano resolves.
QC: frame 1 vs sheet; drift = re-roll. Never edit LOCK.
```

## License

MIT — see [LICENSE](LICENSE).
