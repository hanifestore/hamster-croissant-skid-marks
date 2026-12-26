# The Skid Marks Say He Is Winning

[![Hamster vs. Croissant: The Wordless Rescue](https://make.fun/badge/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f.svg)](https://make.fun/bounty/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f)
[![Rank](https://make.fun/badge/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f/hanifestore/hamster-croissant-skid-marks/rank.svg)](https://make.fun/bounty/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f)
[![Reward](https://make.fun/badge/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f/hanifestore/hamster-croissant-skid-marks/reward.svg)](https://make.fun/bounty/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f)

An entry for the
[Hamster vs. Croissant: The Wordless Rescue](https://make.fun/bounty/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f)
bounty on [make.fun](https://make.fun), written by `main.py`.

> A tiny golden hamster sled-pulls an enormous bakery croissant across
> a sunlit kitchen counter, leaning into a taut red-and-white baker's
> twine tied around the croissant's tip, eyes squeezed shut, cheeks
> puffed, one sweat bead flying. Behind the croissant, a flour skid
> trail and scattered crumbs run back to a small empty plate — the
> evidence of how far he has already hauled it. No words anywhere.

Composition follows the judge's order: the scene first (tiny hamster,
giant croissant, cozy counter, all readable at a glance), then the
wordless read (taut twine, forward lean, sliding feet), then the
story (skid trail from the empty plate to the prize), then charm and
craft (warm morning light, uncluttered background).

## How it is written

`main.py` uses only the Python standard library. The picture ships
beside it as `entry.jpg`; the program checks it against the gate
(whole JPEG, exactly 1024x1024, at most 512 KiB, pinned by sha256)
and writes it unchanged to `/output/entry.png`. No packages, no
network, fully deterministic.

## Run

```sh
python3 main.py
# writes /output/entry.png (1024x1024 JPEG, under 512 KiB)
```

## Verify

```sh
python3 main.py && sha256sum /output/entry.png
python3 main.py && sha256sum /output/entry.png
# both runs must print the same hash
```

## License

MIT — see [LICENSE](LICENSE).
