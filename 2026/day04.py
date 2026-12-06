from pathlib import Path

data = Path(__file__.replace(".py", ".in")).read_text().strip("\n").split("\n")

# --- part 1 ---


def min_instr(barcode: str) -> int:
    length = len(barcode)
    num = 1
    while num < length:
        instr = list(barcode[:num])
        valid = True
        start = num
        while start < length:
            for i in range(min(num, length - start)):
                if instr[i] == "?":
                    instr[i] = barcode[start + i]
                elif barcode[start + i] == "?":
                    continue
                elif instr[i] != barcode[start + i]:
                    valid = False
                    break
            if not valid:
                break
            start += num
        if valid:
            break
        num += 1

    return num


sum = 0
for line in data:
    sum += min_instr(line)

print(sum)


# --- part 2 ---

barcode = "".join(data)
length = len(barcode)

color_map = dict()
for i in range(length):
    if barcode[i] == "?":
        continue
    if barcode[i] not in color_map:
        color_map[barcode[i]] = []
    color_map[barcode[i]].append(i)

num2 = 1
while num2 < length:
    instr = ["?"] * num2
    valid = True

    for color, indices in color_map.items():
        for index in indices:
            r = index % num2
            if instr[r] == "?":
                instr[r] = color
            elif instr[r] != color:
                valid = False
                break
        if not valid:
            break

    if valid:
        break
    num2 += 1

print(num2)
