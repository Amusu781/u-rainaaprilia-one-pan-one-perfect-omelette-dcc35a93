#!/usr/bin/env python3
"""Write one complete omelette recipe to /output/entry.txt.

The recipe is a fixed, hand-written text: exact gram amounts for the eggs,
the fillings and the extras, step-by-step cooking with times and heat, two
variations with quantities, three tips for fluffy, golden, never-rubbery,
and a sensory close. It uses the French fold technique.
"""

import os
import shutil

ENTRY = (
    "ONE PAN, ONE PERFECT OMELETTE — the French fold.\n"
    "3 large eggs (150g), 15g butter, 1g fine salt, 1g black pepper, "
    "15g whole milk, 30g grated Gruyere, 20g chopped chives.\n"
    "1. Whisk eggs, milk, salt and pepper 30 sec until streak-free; rest 1 min.\n"
    "2. Melt butter in a 20cm non-stick pan over medium-low heat, 1 min, until foaming, not brown.\n"
    "3. Pour in eggs; stir slowly with a spatula 20 sec, then let set 30 sec.\n"
    "4. Scatter cheese and chives over the half-set eggs; fold in thirds, 10 sec.\n"
    "5. Slide onto a warm plate; rest 30 sec before cutting.\n"
    "VARIATIONS: (1) Mushroom and thyme: 50g sliced mushrooms sauteed 3 min in "
    "5g butter with 1g thyme. (2) Smoked salmon: 30g salmon, 10g creme fraiche, "
    "5g dill, and skip the salt.\n"
    "TIPS: (1) Fluffy: whisk in the milk and never overbeat; trapped air is the lift. "
    "(2) Golden: medium-low heat only; brown butter means too hot. "
    "(3) Never rubbery: pull it off while the centre still shines; it sets on the plate.\n"
    "Golden outside, custardy inside, buttery and rich."
)


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    _ = input_dir  # No input data is needed for this entry.
    os.makedirs(output_dir, exist_ok=True)
    # Clear only the contents of the output dir, never the dir itself.
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isdir(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    # Gate: UTF-8 text of 1-1000 characters, not only white space.
    assert ENTRY.strip(), "entry must not be only white space"
    assert 1 <= len(ENTRY) <= 1000, f"char count {len(ENTRY)} outside 1-1000"
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
