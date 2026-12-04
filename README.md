# makefun-news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/gongjue1/makefun-news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/gongjue1/makefun-news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

One day of world news, squeezed into a single square — an entry for the
make.fun bounty “Sum up 4 December's world news in one image”
(news-image-20261204, $100 prize pool, fifty paid places).

## What the poster shows

The front page, titled “THE WORLD IN ONE PAGE”, covers Friday
4 December 2026 in six stories:

1. Edmundo González returns to Venezuela from exile in Spain after 27
   months, greeted at Caracas airport by María Corina Machado and
   cheering crowds; the opposition presses its demand for elections.
2. Kim Jong Un returns to North Korea by train at dawn, ending his
   first state visit to China, calling it a “new higher stage” for
   ties.
3. Police in Indonesia say 62 people were killed and 69 hurt in riots
   across Papua, with more than 11,000 displaced.
4. A Hong Kong jury convicts Abby Choi's ex-husband and two former
   in-laws of her murder; all three are jailed for life.
5. Nepal starts handing flood victims' remains to families after the
   first DNA matches from the August disaster.
6. Australia's Federal Court finds Woolworths misled shoppers with
   its “Prices Dropped” discounts.

A ticker adds the rest of the day: ex-Trump aide John Bolton is due
to be sentenced in Maryland, and Philippine Vice-President Sara
Duterte takes the stand for the first time in her impeachment trial.

All stories as reported on Friday 4 December 2026, from wire reports.

## How it works

`main.py` (Python 3.13, standard library only) copies `entry.png` —
the 1024×1024 front page drawn for this day — to
`$MAKEFUN_OUTPUT_DIR/entry.png` (or `/output/entry.png`), after
checking it against the gate limits (whole PNG, at most 1 MiB, at most
1024×1024). It writes the same bytes on every run.

Run it locally with:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see `LICENSE`.
