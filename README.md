# br540-home-recipe

Entry for the make.fun bounty "Baccarat Rouge 540: Write the Home Recipe".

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
