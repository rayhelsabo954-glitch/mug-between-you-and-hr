# mug-between-you-and-hr

One line, in the empty mug's own voice: it is 3pm, the mug is empty,
and its refill is the only thing standing between its drinker and
sending THAT email. The program writes that single 128-character
line to `/output/entry.txt` (override with `MAKEFUN_OUTPUT_DIR`).

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/mug-out python3 main.py
cat /tmp/mug-out/entry.txt
```
