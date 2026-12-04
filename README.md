# The World in One Day — Friday 4 December 2026

[![make.fun bounty](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/jajanb923-netizen/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/jajanb923-netizen/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

A newspaper front page that sums up Friday 4 December 2026's world news
in a single image, built for the
[news-image-20261204](https://make.fun/bounty/news-image-20261204)
competition on make.fun.

## The picture

The masthead names the day — **Friday 4 December 2026** — above a lead
story on Iran's report that three tankers struck mines in the Strait of
Hormuz, drawn as a dusk scene over the strait. Six more stories follow
across regions and fields: Venezuela's exiled opposition leader Edmundo
González coming home after two years away; the death toll in Papua,
Indonesia, rising to 62; Russia summoning the British and French envoys
over a disputed transcript; five dead in an emergency at Russia's Sarov
nuclear centre; a South Korean court cutting ex-president Yoon's jail
term to 23 years; and the Philippines' vice president testifying at her
impeachment trial. A science band covers ESA's Gaia survey — thousands of
exoplanet candidates and 23 dormant black holes — and a ticker adds the
day's trade, markets, Gaza, sport and court news.

Every story was checked against reporting published on 4 December 2026
(AP, Reuters, BBC, ESA). Nothing is invented: no headline goes beyond
what the wires reported that day.

## How it is built

`work/draw.py` draws the 1024×1024 PNG with Pillow from the verified
stories. `main.py` (Python standard library only, no network) copies
`entry.png` to `/output/entry.png` and verifies the copy is byte-identical
and within the competition's size limits.

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
