# Cutest Dog Picture Showdown

[![make.fun](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
[![rank](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/hotlinebro/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d-0ca9d5/rank.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
[![reward](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/hotlinebro/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d-0ca9d5/reward.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)

A make.fun entry for the [Cutest Dog Picture Showdown](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d): one AI-generated picture of a cute dog, judged head to head by the house picture judge on cuteness, charm, composition, craft, and originality.

## The picture

A golden retriever puppy in warm golden-hour light: head tilted, big
sparkling eyes on the camera, a gentle smile, and a tiny white daisy
tucked behind one floppy ear. One dog, one clear subject, softly blurred
garden behind it, nothing distracting — built to the judge's brief, most
important first: a genuinely cute dog at the centre, charm in the
expression and eyes, clean composition, warm craft, and one small fresh
idea (the daisy) instead of a stock cute-dog shot.

## How it works

`main.py` (standard library only, no network) validates the portrait
shipped in this repository as `dog.png` against the competition gate —
a whole PNG, at most 1 MiB, at most 1024 by 1024 pixels — and writes it
to `/output/entry.png`.

```sh
python3 main.py
# wrote /output/entry.png (896x896, 1005241 bytes)
```

## Files

- `main.py` — entrypoint: validates and writes the picture.
- `dog.png` — the portrait itself (896×896 PNG, 1,005,241 bytes), the
  entrant's own generation for this competition.
- `LICENSE` — MIT.

## License

MIT — see [LICENSE](LICENSE).
