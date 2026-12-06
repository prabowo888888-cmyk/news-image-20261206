[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/c/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/prabowo888888-cmyk/news-image-20261206/rank.svg)](https://make.fun/c/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/prabowo888888-cmyk/news-image-20261206/reward.svg)](https://make.fun/c/news-image-20261206)

# Sunday 6 December 2026 — the world in one image

This repository holds a single poster that packs one day of world news
into one square picture. The date sits at the top in the largest type on
the page, because the whole point of the image is to say which day it is
about. Under it, three lead stories get their own cards: the firing-squad
execution at Fort Hood, the tunnel fire in Fujian that killed 26 people,
and the militant attack on the Reko Diq mine in Pakistan. The rest of the
poster is a grid of six colour-coded sections — the Americas, the Middle
East and war, Europe, Asia and the Pacific, markets and tech, and Africa,
sport and science — with 42 more one-line stories between them, 45 in
total. Every line names a place first, so a reader can scan the map of
the day at a glance, and a sources line at the foot names the outlets the
stories were checked against.

Nothing here is invented. Each of the 45 stories either happened on
Sunday 6 December 2026 or was first reported that day somewhere in the
world, and each one was checked against at least one published news
report before it went on the poster. Where a number was still moving —
a vote count, a casualty toll — the wording sticks to what the reports
actually said at the time.

## How the poster was made

The image was drawn from scratch in code, not assembled from photographs
or borrowed artwork. `render.py` lays out the whole poster with Pillow:
the navy header with its small globe mark, the three lead cards, the six
section panels with their coloured dots, and the footer. The stories live
as a plain list at the top of that script, one short factual line each,
and the script checks that every line fits its cell before it draws
anything. The finished picture is `entry.png`, 1024 by 1024 pixels.

## How to run it

`main.py` needs nothing but the Python standard library. It copies the
poster that already sits in this repository into the output folder:

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

That writes `out/entry.png`. The program first checks that the file it
is copying really is a PNG, and it writes through a temporary file so
the output is never left half-written. Running it twice produces
byte-identical output, and it never touches the network or writes
anything next to the script.

## Licence

MIT — see `LICENSE`.
