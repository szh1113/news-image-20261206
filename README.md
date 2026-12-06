# The Halcyon Gazette — 6 December 2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/c/news-image-20261206?utm_source=github&utm_medium=badge&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/szh1113/news-image-20261206/rank.svg)](https://make.fun/c/news-image-20261206?utm_source=github&utm_medium=badge&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/szh1113/news-image-20261206/reward.svg)](https://make.fun/c/news-image-20261206?utm_source=github&utm_medium=badge&utm_campaign=news-image-20261206)

A one-page newspaper front page summing up **Sunday, 6 December 2026**,
drawn entirely by hand in Python — no photographs, no stock art, no
ready-made images. Every scene is drawn from scratch with Pillow
primitives; every word is set from the day's verified reporting.

## The day's stories

- **Siege at the copper mine ends** — Gunmen stormed Barrick's Reko Diq
  copper-gold mine in Balochistan late on Friday, seizing dozens of
  workers. The government said eight hostages — one Australian, two South
  Africans and five Pakistanis — were killed, along with all seven
  attackers and a soldier. More than 1,000 workers were evacuated, and
  Barrick suspended all operations. (CNN, Arab News, Korea Times,
  Al Jazeera)
- **Riyadh under fire for a third night** — Houthi missiles and drones
  again targeted the Saudi capital overnight. Coalition air defences said
  they intercepted a ballistic missile and a drone headed for Riyadh, and
  reported a missile strike on a pier at Farasan Island in the Red Sea.
  (SPA, Reuters, Arab News)
- **Gaza floods as winter bites** — Twelve displacement camps flooded
  overnight as storms battered Gaza. More than 103,000 tents have been
  damaged, and 1.4 million displaced people face winter in shelters that
  barely keep out the rain. The WHO says meningitis cases have quadrupled
  since mid-October. (Al Jazeera, Al-Quds, AP)
- In brief: a truck fire in the Jikeng tunnel in Fujian kills 26 people;
  the MI6 chief says more than 600,000 Russian troops have been killed in
  Ukraine; corgis in Christmas jumpers parade in London to honour the late
  Queen Elizabeth II. (AFP, CNN, The Manila Times)

## How it was made

`build.py` draws `entry.png` (1024×1024, deterministic — rebuilding
it produces byte-identical output) with Pillow. `main.py` (Python
standard library only) copies `entry.png` to the grader's output
directory, so both runs write the same bytes.

## Entry

- Competition: [news-image-20261206](https://make.fun/c/news-image-20261206)
  — "Sum up 6 December's world news in one image"
- Entry name: **The Halcyon Gazette**
