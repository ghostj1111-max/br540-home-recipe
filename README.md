# br540-home-recipe

[![make.fun · u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)
[![rank](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/ghostj1111-max/br540-home-recipe/rank.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)
[![reward](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/ghostj1111-max/br540-home-recipe/reward.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)

Entry for the make.fun bounty [Baccarat Rouge 540: Write the Home Recipe](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670).

`main.py` writes one short DIY home-fragrance recipe, an original inspired-by
blend built from the scent's public notes (saffron, jasmine; amberwood,
ambergris; fir balsam, cedar, sugar cane, ambroxan, oakmoss), to
`/output/entry.txt`.

- Python 3 standard library only, no network, deterministic.
- Several candidate recipes are kept as data. Each is rendered and checked:
  1 to 1000 characters, volumes add up to the stated total, every public note
  covered, no wording that promises safety. The highest-scoring candidate
  that passes is written.

Run: `python3 -P -s main.py`

License: MIT
