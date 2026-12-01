#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes a single upgraded instant-noodle recipe for exactly ONE pack to
/output/entry.txt. Deterministic: the same text on every run.
"""

import os

RECIPE = """SMOKY PEANUT-MISO BUTTER NOODLES

NEED: 1 pack instant noodles (keep sachet), 1 tsp miso, 1 tbsp peanut butter, 15 g butter, 1 egg, 2 spring onions, ½ lime, 1 tsp chilli flakes, ½ tsp sugar.

BROTH: Whisk miso, peanut butter, sugar and half the sachet into 350 ml water. Boil on high, 2 min.

COOK (6 min): Add noodles; 2 min on medium-high, lifting strands apart. Slide egg in; 3 min more on medium - yolk jammy. Lift out. Stir in butter, lime juice, chilli flakes; 30 sec on low till glossy.

SERVE: Noodles in a bowl, broth over, egg halved on top, spring onions and golden shards (Tip 3) scattered.

VARIATIONS: (1) Tom yum - tom yum paste for the miso, 4 basil leaves. (2) Breakfast - cream cheese for the peanut butter, fried egg on top.

TIPS: (1) Cook noodles 1 min short of packet time - they finish in the broth. (2) Melt butter on low; boiled butter turns greasy. (3) Crunch topping: fry a palmful of dry noodles in 1 tsp oil, 30 sec, till golden - crunch keeps it from going soggy."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
