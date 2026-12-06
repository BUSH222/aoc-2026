colors = list("roygbv")

with open("inputs/4_input.txt") as f:
    items = [k.strip() for k in f.readlines()]

bigbarcode = "".join(items)

# bigbarcode = 'rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r'
# print(len(bigbarcode))


for i in range(1, len(bigbarcode) + 1):
    sequence = list("?" * i)
    works = True
    for j, item in enumerate(bigbarcode):
        if item == "?":
            continue
        elif sequence[j % len(sequence)] == "?" and item != "?":
            sequence[j % len(sequence)] = item
        elif sequence[j % len(sequence)] == item:
            continue
        elif sequence[j % len(sequence)] != item:
            works = False
            # print(''.join(sequence))
            # print(item)
            # print(len(sequence))
            break
    if works:
        print(sequence)
        print(len(sequence))
        break
