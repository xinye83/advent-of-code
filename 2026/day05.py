# [oct] [0->7] [1->9] [bksp] [*9] [/2] [4] [9] [*8]


def noop(input: list[str]) -> list[str]:
    return input


def button_oct(input: list[str]) -> list[str]:
    return list(str(oct(int("".join(input))))[2:])


def button_0to7(input: list[str]) -> list[str]:
    for i in range(len(input)):
        if input[i] == "0":
            input[i] = "7"
    return input


def button_1to9(input: list[str]) -> list[str]:
    for i in range(len(input)):
        if input[i] == "1":
            input[i] = "9"
    return input


def button_bksp(input: list[str]) -> list[str]:
    if len(input) == 1:
        input[0] = "0"
    else:
        input.pop()
    return input


def button_mul9(input: list[str]) -> list[str]:
    return list(str(int("".join(input)) * 9))


def button_div2(input: list[str]) -> list[str]:
    return list(str(int("".join(input)) // 2))


def button_append4(input: list[str]) -> list[str]:
    if len(input) == 1 and input[0] == "0":
        input[0] = "4"
    else:
        input.append("4")
    return input


def button_append9(input: list[str]) -> list[str]:
    if len(input) == 1 and input[0] == "0":
        input[0] = "9"
    else:
        input.append("9")
    return input


def button_mul8(input: list[str]) -> list[str]:
    return list(str(int("".join(input)) * 8))


all_buttons = [
    noop,
    button_oct,
    button_0to7,
    button_1to9,
    button_bksp,
    button_mul9,
    button_div2,
    button_append4,
    button_append9,
    button_mul8,
]

# --- part 1 ---

all_results = set()

for i in range(len(all_buttons)):
    for j in range(len(all_buttons)):
        for k in range(len(all_buttons)):
            input = ["0"]
            input = all_buttons[i](input)
            input = all_buttons[j](input)
            input = all_buttons[k](input)
            all_results.add(int("".join(input)))

print(sum(all_results))

# --- part 2 ---

all_results2 = list()
all_results2.append(0)

start = 0
length = 1
while length > 0:
    new_length = 0
    for i in range(start, start + length):
        for j in range(1, len(all_buttons)):
            input = list(str(all_results2[i]))
            input = all_buttons[j](input)
            if len(input) > 4:
                continue
            num = int("".join(input))
            if num not in all_results2:
                new_length += 1
                all_results2.append(num)

    start += length
    length = new_length

print(sum(all_results2))
