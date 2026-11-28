# THE DAILY WORLD — 27 November 2026 in one page

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/inl-xin/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/inl-xin/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

Entry for the make.fun bounty `news-image-20261127` ("Sum up 27 November's
world news in one image"), by @inl-xin.

## The image

A one-page newspaper, "THE DAILY WORLD", summing up Friday 27 November
2026 in 21 panels on a cream ground, with a pink-accented masthead, a
six-number strip and, along the bottom, a compact Equal Earth world map
strip (Natural Earth 110m data embedded in `main.py`) dotted with every
story's location:

- **Heroes** — Russian cruise missiles cross into Poland; a drone attack
  kills two Italian technicians in Kuwait; Wall Street caps its best
  week since April 2025.
- **18 more panels** — Trump says victory over Iran is "at hand", Saudi
  coalition strikes 50 Houthi targets, tankers hit mines at Hormuz, five
  Gaza City buildings levelled, Ukraine's laser downs a jet drone,
  Zelenskyy to the BBC, China stocks surge the most in two years, Asia
  and Europe rally as gold jumps 2.9%, Bitcoin slips below $60,000, the
  EU budget clash, the UN famine warning, Mexico's DEA complaint,
  Saudi–Turkish defence talks in Pakistan, airlines' $350bn fuel bill,
  Argentina suspends its primaries, a M5.0 quake near Vanuatu and the
  Steelers' Black Friday win.
- An **ALSO** strip carries two briefs with their real dates (the
  Thanksgiving NFL games of Thu 26 Nov and the Cairo tanker fire of
  Wed 25 Nov), and a **DATE CHECK** box says plainly which stories
  happened before Friday and were reported or resolved on the day.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Writes `out/entry.png` (1024×1024, under 1 MiB, byte-identical on
repeat runs). Python 3 standard library only for this fallback build;
no network.

The same front page is also produced by a single-file drawing program
kept in this repository's history: `main.py` with the Natural Earth map
data, both fonts and all 21 flat-vector illustrations embedded in the
one file (Pillow only, no other files read). Both builds write the
identical `entry.png`.
