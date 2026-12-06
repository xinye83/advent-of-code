from pathlib import Path

data = Path(__file__.replace(".py", ".in")).read_text().strip("\n").split("\n")

# --- part 1 ---

tree_map = dict()

for i in range(len(data)):
    tree_map[i] = list()
    for j in range(len(data[i])):
        if data[i][j] == "#":
            tree_map[i].append(j)

num_squares = 0

for i, js in tree_map.items():
    for j1 in js:
        for j2 in js:
            if j2 <= j1:
                continue

            side = j2 - j1
            if i + side not in tree_map:
                continue
            if j1 not in tree_map[i + side]:
                continue
            if j2 not in tree_map[i + side]:
                continue

            num_squares += 1

print(num_squares)

# --- part 2 ---

trees = list()

for i, js in tree_map.items():
    for j in js:
        trees.append((i, j))

num_squares_2 = 0

for i in range(len(trees)):
    for j in range(i + 1, len(trees)):
        i1, j1 = trees[i]
        i2, j2 = trees[j]

        d1 = i2 - i1
        d2 = j2 - j1

        # (d1,d2) (d2,-d1) (-d1,-d2) (-d2,d1)
        i3 = i2 + d2
        j3 = j2 - d1

        if i3 in tree_map and j3 in tree_map[i3]:
            if i3 - d1 in tree_map and j3 - d2 in tree_map[i3 - d1]:
                num_squares_2 += 1

        # (d1,d2) (-d2,d1) (-d1,-d2) (d2,-d1)
        i3 = i2 - d2
        j3 = j2 + d1

        if i3 in tree_map and j3 in tree_map[i3]:
            if i3 - d1 in tree_map and j3 - d2 in tree_map[i3 - d1]:
                num_squares_2 += 1

print(int(num_squares_2 / 4))
