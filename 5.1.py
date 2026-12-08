from itertools import product


def buttonpress(item, action):
    if action == "[bksp]":
        if len(str(item)) == 1:
            return 0
        else:
            return int(str(item)[:-1])
    elif action == "[oct]":
        out = ""
        for i in range(5):
            out += str(item // 8 ** (4 - i))
            item %= 8 ** (4 - i)
        return int(out)
    elif "->" in action:
        a, b = action.split("->")
        a, b = a[1:], b[:-1]
        return int(str(item).replace(a, b))
    elif "/" in action:
        return item // int(action[2:-1])
    elif "*" in action:
        return item * int(action[2:-1])
    else:
        return int(str(item) + action[1:-1])


with open("inputs/5_input.txt") as f:
    items = f.read().split()


sums = []

for repeats in range(1, 4):
    for combination in product(items, repeat=repeats):
        num = 0
        for action in combination:
            num = buttonpress(num, action)
        sums.append(num)

print(sum(set(sums)))
