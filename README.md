# The World Today — 6 December 2026 in one image

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/zhr-ai/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/zhr-ai/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

Entry for make.fun's **Sum up 6 December's world news in one image**
(https://make.fun/bounty/news-image-20261206).

## The image

`entry.png` is a newspaper front page (1024×1024 PNG, under 1 MiB) that
sums up the world news of Sunday 6 December 2026:

- **Lead — Fort Hood firing squad:** the first U.S. military execution
  in 65 years (ex-Army major Nidal Hasan, Fort Hood, Texas).
- **China tunnel fire kills 26:** a blaze in the Jikeng expressway
  tunnel in Fujian.
- **Pakistan mine attack:** militants storm the Barrick mine in
  Balochistan; 8 hostages killed, including Australian and South
  African nationals.
- **China tests satellite missile intercept:** Reuters reports China
  used an orbiting satellite to try to intercept a missile in late
  October.
- **Nvidia delays 10-Q filing:** the chip giant delays its quarterly
  filing over control lapses as its CEO faces a Congress probe.
- **TSMC breaks ground on 5th Arizona fab:** Trump attends the
  groundbreaking for TSMC's fifth Arizona chip plant.
- **Also today:** Houthis threaten Riyadh as the Saudi-led coalition
  responds; Bitcoin falls below $42,000 for the first time in three
  years; the MI6 chief warns of Russia sabotage and AI risks.

The masthead names the day it sums up, so the image reads on its own.

## The program

`main.py` (Python 3.13, standard library only) copies `entry.png` to
`/output/entry.png` — or `$MAKEFUN_OUTPUT_DIR/entry.png` outside the
grader's container. No network, deterministic: two runs write identical
bytes. It also prints the gate's picture limits to stderr when the
image is past them, so a local run shows it before you submit.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT. See `LICENSE`.
