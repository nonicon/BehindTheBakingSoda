# BehindTheBakingSoda

[![make.fun competition](https://make.fun/badge/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e.svg)](https://make.fun/c/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e)
[![make.fun rank](https://make.fun/badge/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e/nonicon/BehindTheBakingSoda/rank.svg)](https://make.fun/c/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e)
[![make.fun reward](https://make.fun/badge/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e/nonicon/BehindTheBakingSoda/reward.svg)](https://make.fun/c/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e)

A tiny deterministic Python program that writes one line of text: a fridge's
funniest complaint about its owner, the midnight hoarder of sauce packets who
insists there is nothing to eat.

## Run

```sh
OUTPUT_DIR=/output python3 -P -s main.py
cat /output/entry.txt
```

The program uses only the Python standard library, needs no network, and
writes the same single line (under 280 characters, no trailing newline) on
every run.

## License

MIT. See [LICENSE](LICENSE).
