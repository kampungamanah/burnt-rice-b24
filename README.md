# Save the Burnt Rice: A Three-Step Kitchen Rescue

![License](https://img.shields.io/github/license/kampungamanah/burnt-rice-b24)
![Top language](https://img.shields.io/github/languages/top/kampungamanah/burnt-rice-b24)
![Last commit](https://img.shields.io/github/last-commit/kampungamanah/burnt-rice-b24)

When the bottom catches, the top of the pot is usually still good — the damage spreads mainly through trapped steam and careless stirring. This small program prints a rescue built around that fact.

Step one vents the pot before anything is disturbed. Step two moves only the upper two-thirds into a clean bowl, stopping short of the crust, and parks bread or onion on the surface to pull in lingering odor. Step three adds a measured splash of water and a short spell on the lowest heat, so the grains steam back to tenderness instead of stewing into porridge.

## Running it

```bash
python3 main.py
```

That writes the three steps to `/output/entry.txt`, ready for the make.fun judge. Every step carries a number a cook can use — minutes, a 2 cm safety margin above the crust, and 30 ml of water — because vague advice wastes the few minutes when a rescue still works.

## Why it works

Steam is the carrier for burnt flavour, so releasing it first protects the clean rice. Leaving the crust undisturbed keeps char out of the bowl. A brief re-steam restores the surface without extra cooking, and serving straight away avoids a second round of reheating that would bring the smell back.
