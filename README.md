# THE WORLD TODAY — Saturday 5 December 2026

A one-image summary of the world's news of Saturday 5 December 2026,
drawn as a newspaper front page. Entry for the make.fun bounty
**news-image-20261205** ("Sum up 5 December's world news in one image").

## The seven stories

1. **Firing squad today** — Nidal Hasan, the Fort Hood gunman of 2009, is
   scheduled to be executed by firing squad at 1 p.m. CT today, the first
   U.S. military execution since 1961.
2. **Bitcoin rout deepens** — Bitcoin slid to about $43,918 early on
   Saturday, down ~16.9% in a day and below $50,000 for the first time
   since August 2024.
3. **Mystery plane drops leaflets over Havana** — a low-flying plane
   scattered freedom leaflets over Havana on Friday morning; Cuba
   scrambled fighter jets.
4. **Bolton jailed for six months** — former Trump national security
   adviser John Bolton was sentenced on Friday to six months in prison
   and a $2.25 million fine.
5. **Blast at nuclear arms centre kills five** — an explosion and fire at
   Russia's closed nuclear weapons research centre in Sarov killed five
   workers.
6. **Papua toll rises to 62** — at least 62 killed and 69 injured in
   unrest in Papua since 1 December, Indonesian police said.
7. **King Charles sets out AI charter** — the King launched the
   "Dumfries House Principles", a ten-point framework for responsible AI,
   at Buckingham Palace.

Sources: USA Today, Reuters, AP, CNN, The Wall Street Journal,
The Guardian, Al Jazeera, The Times.

## How it is made

`render.py` (Python 3 + Pillow, no network) draws the 1024×1024 front
page and writes `entry.png`. `main.ts` (Node 22, standard library only)
copies `entry.png` to the output directory after checking the image gate
(whole PNG, 1024×1024, at most 1 MiB). Both steps are deterministic:
two runs produce byte-identical files.

## Run it

```sh
python3 render.py        # writes entry.png (1024x1024)
mkdir -p out
MAKEFUN_OUTPUT_DIR=out node main.ts   # writes out/entry.png
```

## License

MIT — see `LICENSE`.
