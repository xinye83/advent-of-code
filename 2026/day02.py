from functools import lru_cache
from pathlib import Path

data = Path(__file__.replace(".py", ".in")).read_text().strip("\n")

pattern = "roygbv"


@lru_cache(maxsize=None)
def distance(start: str, end: str) -> int:
    d = pattern.index(end) - pattern.index(start)
    if d <= 0:
        d += len(pattern)
    return d


# --- part 1 ---

total_distance = 0

start = "r"
for i in range(len(data)):
    total_distance += distance(start, data[i])
    start = data[i]

print(total_distance)

# --- part 2 ---

print(6 * len(data) - 5)
