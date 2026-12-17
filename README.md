# Cold Brew Formula

![make.fun](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)
![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/ukyo9k/cold-brew-formula-dec17/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/ukyo9k/cold-brew-formula-dec17/reward.svg)

Entry for the make.fun bounty [The 3-Minute Barista Cold Brew Concentrate Formula](https://make.fun/c/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f).

A deterministic, standard-library-only Python program that writes one
cold brew concentrate recipe (178 characters) to `/output/entry.txt`:
a 1:5 concentrate (100g medium-roast coffee, raw-sugar coarse, to 500g
water) steeped 16 hours, paper-filtered without squeezing the grounds,
with a measured 0.5g of salt as the anti-bitterness secret, diluted 1:2
to serve.

## Run

```sh
python3 main.py
cat /output/entry.txt   # falls back to ./output/entry.txt if /output is not writable
```

No dependencies, no network. Running it twice produces identical bytes;
the program self-checks that the recipe is a single line of 1-180
characters with no double spaces before writing.

## License

MIT — see [LICENSE](LICENSE).
