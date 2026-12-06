from functools import lru_cache
from pathlib import Path
import copy

data = Path(__file__.replace(".py", ".in")).read_text().strip("\n").split("\n")

grid = dict()
for line in data:
    a, bs = line.split("-")
    a = int(a)
    for b in bs.split(","):
        b = int(b)
        if a not in grid:
            grid[a] = set()
        grid[a].add(b)
        if b not in grid:
            grid[b] = set()
        grid[b].add(a)

# --- part 1 ---

# remove all edges and corners, repeat until there is only one ID left

grid1 = copy.deepcopy(grid)

while len(grid1) > 1:
    to_remove = list()
    for id in grid1:
        if len(grid1[id]) == 2 or len(grid1[id]) == 3:
            to_remove.append(id)
    for id in to_remove:
        del grid1[id]
    for id in grid1:
        grid1[id] = {x for x in grid1[id] if x not in to_remove}

print(list(grid1.keys())[0])

# --- part 2 ---

grid2 = copy.deepcopy(grid)


@lru_cache(maxsize=None)
def distance(id1: int, id2: int) -> int:
    if id1 == id2:
        return 0
    if id1 > id2:
        return distance(id2, id1)

    distances = [[id1]]

    while True:
        d = len(distances)
        p = list()

        for id in distances[d - 1]:
            for n in grid2[id]:
                if (
                    n not in p
                    and n not in distances[d - 1]
                    and (d == 1 or n not in distances[d - 2])
                ):
                    p.append(n)

        if id2 in p:
            return d
        distances.append(p)


@lru_cache(maxsize=None)
def num_shortest_paths(id1: int, id2: int) -> int:
    if id1 == id2:
        return 1

    count = 0
    d = distance(id1, id2)
    for n in grid2[id1]:
        if distance(n, id2) == d - 1:
            count += num_shortest_paths(n, id2)
    return count


print("Distance from 1 to 2:", distance(1, 2))
print("Distance from 1 to 3:", distance(1, 3))
print("Distance from 2 to 3:", distance(2, 3))
print("Number of shortest paths from 1 to 2:", num_shortest_paths(1, 2))
print("Number of shortest paths from 1 to 3:", num_shortest_paths(1, 3))
print("Number of shortest paths from 2 to 3:", num_shortest_paths(2, 3))

print("Distance from 2026 to 1:", distance(2026, 1))
print("Distance from 2026 to 2:", distance(2026, 2))
print("Distance from 2026 to 3:", distance(2026, 3))
print("Number of shortest paths from 2026 to 1:", num_shortest_paths(2026, 1))
print("Number of shortest paths from 2026 to 2:", num_shortest_paths(2026, 2))
print("Number of shortest paths from 2026 to 3:", num_shortest_paths(2026, 3))

# ID 2026 (x, y)
# ID 1 (47,30)
# ID 2 (29,59)
# ID 3 (56,35)

# |x-47| + |y-30| = 38
# |x-29| + |y-59| = 9
# |x-56| + |y-35| = 42

# Number of shortest paths from 2026 to 1: 5414950296
# Number of shortest paths from 2026 to 2: 126
# Number of shortest paths from 2026 to 3: 513791607420

x1 = min(47 - 38, 29 - 9, 56 - 42)
x2 = max(47 + 38, 29 + 9, 56 + 42)
y1 = min(30 - 38, 59 - 9, 35 - 42)
y2 = max(30 + 38, 59 + 9, 35 + 42)


def a_choose_b(a: int, b: int) -> int:
    if b > a:
        return 0
    if b == 0 or b == a:
        return 1
    if b == 1 or b == a - 1:
        return a

    c = 1
    for i in range(1, b + 1):
        c *= i + (a - b)
    for i in range(1, b + 1):
        c /= i
    return c


for x in range(x1, x2 + 1):
    for y in range(y1, y2 + 1):
        if not abs(x - 47) + abs(y - 30) == 38:
            continue
        if not abs(x - 29) + abs(y - 59) == 9:
            continue
        if not abs(x - 56) + abs(y - 35) == 42:
            continue
        if not a_choose_b(abs(x - 47) + abs(y - 30), abs(x - 47)) == 5414950296:
            continue
        if not a_choose_b(abs(x - 29) + abs(y - 59), abs(x - 29)) == 126:
            continue
        if not a_choose_b(abs(x - 56) + abs(y - 35), abs(x - 56)) == 513791607420:
            continue
        print("Found solution:", x, y)
