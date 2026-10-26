# 06 · Content pipeline

## Current state
Extracting data from ~2 000–3 000 official episodes on YouTube. Key games:
Asocijacije, Ko zna zna, Spojnice, Korak po korak.

## How to use the extracted data (legally safer)
- Treat it as a **reference corpus**: format, difficulty curve, category mix, clue style,
  how final solutions relate to columns.
- Do **not** ship TV puzzles one-to-one (see `03-legal.md`). Fans also know them.
- Ko zna zna: rewrite questions; facts are free, wording is not.
- Spojnice: factual pairs are fine; build your own sets.
- Korak po korak: write original clue sets around factual descriptions.
- Asocijacije: creative works, generate original ones (LLM + human curation).

## Build the dictionary first
- Slagalica (word game) and Moj broj need no content, only a Serbian word list and a solver.
- Both can ship on day one while the question DB grows.
- Base sources: Serbian Wiktionary dump, Hunspell sr dictionaries.
- Handle Cyrillic/Latin, ć/č/đ/š/ž, and inflections (decide what counts as a valid word).

## Grow the database
- LLM generation + human curation for Asocijacije, with difficulty tagging.
- **User-submitted content**: in-app "predloži asocijaciju" with a review queue; credit the
  author on the puzzle. Solves legal risk and volume together.
- Store solve rate per item from real matches; use for difficulty and for retiring bad items.

## Schema hints
- Every item: id, game type, difficulty (initial + learned), categories, language script
  normalized form, author/source, review status, times served, solve rate.
- Asocijacije: 4 columns × 4 fields, 4 column solutions, 1 final solution, accepted
  alternative spellings per solution.
