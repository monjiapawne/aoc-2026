from collections import Counter
from pathlib import Path

lines = (Path(__file__).parent / "input.txt").read_text()

counter = Counter(lines.splitlines())

total = 1
for id, _ in counter.most_common()[-3:]:
    total *= int(id)

print(total)
