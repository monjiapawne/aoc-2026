from collections import Counter
from math import prod
from pathlib import Path


def one(lines: list[str]):
    counter = Counter(lines)
    return prod(int(id) for id, _ in counter.most_common(3))


def two(lines: list[str]):
    counter = Counter(lines)
    return prod(int(id) for id, _ in counter.most_common()[-3:])


lines = (Path(__file__).parent / "input.txt").read_text().splitlines()
print(one(lines))
print(two(lines))
