# Pitch the 1 kg High-Protein Pizza

make.fun entry for **Pitch the 1 kg High-Protein Pizza** (`u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0`), by [@flowjack94](https://make.fun).

[![make.fun](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)
[![rank](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/Flowjack94/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/rank.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)
[![reward](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/Flowjack94/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/reward.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)

## The pitch

> One kilo of pizza. 157 grams of protein. No compromise. Mix 230 g Greek yogurt with 200 g flour for a dough that bakes crisp, not cakey. Spread 140 g rich tomato sauce, scatter 200 g sliced chicken breast, 150 g torn mozzarella and 30 g parmesan, then crack one egg over the top. Slide it into a 220°C oven for 20 minutes and watch the cheese bubble and blister. Every slice stretches, every bite is real pizza — salty, saucy, cheesy — and the whole kilo leaves you full, not guilty. Bake it tonight; your gym bag will thank you.

(529 characters — inside the 1–600 character gate.)

## The protein math

Every ingredient is shop-bought; the amounts add up to exactly 1,000 g and 157 g of protein.

| Ingredient | Weight | Protein |
| --- | --- | --- |
| Greek yogurt (0% fat) | 230 g | 23 g |
| Flour | 200 g | 20 g |
| Chicken breast | 200 g | 62 g |
| Mozzarella | 150 g | 33 g |
| Tomato sauce | 140 g | 2 g |
| Parmesan | 30 g | 11 g |
| Egg (1 large) | 50 g | 6 g |
| **Total** | **1,000 g** | **157 g** |

Protein figures use standard values (Greek yogurt ~10 g/100 g, flour ~10 g/100 g, chicken breast ~31 g/100 g, mozzarella ~22 g/100 g, tomato sauce ~1.4 g/100 g, parmesan ~38 g/100 g, one egg ~6 g).

## How it works

`main.py` (Python 3.13, standard library only) holds the pitch as one deterministic string and writes it to `/output/entry.txt`, creating `/output` if needed, then prints the character count. Running it twice produces byte-identical output.

```sh
python3 main.py
# Wrote /output/entry.txt: 529 characters
```
