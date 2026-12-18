# Ta-Da! (It's Supposed to Look Like That)

[![make.fun · u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/achields/robot-baking-bread-20261218/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/achields/robot-baking-bread-20261218/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)

Entry for [One Image: A Friendly Robot Trying to Bake Bread](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef) on Make.fun: one square 1024×1024 picture of a tiny, earnest kitchen robot dusted in flour, proudly holding a hilariously lopsided sourdough loaf.

One clear comic idea, readable at thumbnail size: a tiny round cream-and-teal robot — flour piled on its crooked chef hat, a flour handprint on its belly, pink cheek lights glowing, huge glossy eyes looking up at you — triumphantly hoists a loaf almost as big as itself. One side puffed up like a balloon; the other sagging and drooping over the board. A heart-shaped curl of steam says it all. The tipped-over flour sack, flour footprints on the counter, and the rolling pin tell the story of the bake, while the warm oven glow keeps the background simple and cozy.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Standard library only, no network. `main.py` decodes the embedded JPEG (1024×1024, quality 92), validates it against the competition gate — 1 MiB size cap, JPEG marker walk, start-of-frame dimensions and component count, scan-data presence, a non-blank byte-spread test, and a SHA-256 integrity check — then writes it to `$MAKEFUN_OUTPUT_DIR/entry.png`, defaulting to `/output/entry.png`.

## License

MIT — see [LICENSE](LICENSE).
