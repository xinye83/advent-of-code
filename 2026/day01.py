from pathlib import Path

data = Path(__file__.replace(".py", ".in")).read_text().strip("\n").split("\n")

# --- part 1 ---

count = dict()

for line in data:
    num = int(line)
    if num not in count:
        count[num] = 1
    else:
        count[num] += 1

temp = sorted(count.items(), key=lambda item: item[1], reverse=True)
print(temp[0][0] * temp[1][0] * temp[2][0])

# --- part 2 ---
print(temp[-1][0] * temp[-2][0] * temp[-3][0])
