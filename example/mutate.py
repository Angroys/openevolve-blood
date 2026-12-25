"""A stand-in for a model: moves one number of the current program by a random step.

Reads {"model", "system", "user", "seed"} as JSON and prints a SEARCH/REPLACE block.
"""
import json
import random
import re
import sys


def answer(prompt, seed):
    current = prompt[prompt.rindex("# Current Program"):]
    lines = re.findall(r"^    [xy] = \S+$", current, re.MULTILINE)
    rng = random.Random(seed)
    old = rng.choice(lines[:2])
    name, number = old.strip().split(" = ")
    new = f"    {name} = {float(number) + rng.gauss(0, 0.6):.4f}"
    return f"Move {name}.\n\n<<<<<<< SEARCH\n{old}\n=======\n{new}\n>>>>>>> REPLACE\n"


if __name__ == "__main__":
    request = json.load(sys.stdin)
    print(answer(request["user"], request["seed"]))
