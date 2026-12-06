from itertools import product

colors = list("roygbv")

with open("inputs/4_input.txt") as f:
    items = [k.strip() for k in f.readlines()]

# temp = '''
# rgbrgbrgbr
# ?rv
# o??v???y
# ??bg?v??
# ??b?????
# ???
# '''

# items = [k.strip() for k in temp.split()]


def print_barcode(sequence, barcode):
    for i, item in enumerate(barcode):
        if item == "?" or sequence[i % len(sequence)] == item:
            continue
        else:
            return False

    return True


totalprintcost = 0

for i, item in enumerate(items):
    if i % 40 == 0:
        print(f"{i / len(items) * 100}%")
    for patternlength in range(1, max(len(item_) for item_ in items) + 2):
        c = True
        for pattern in product(colors, repeat=patternlength):
            if print_barcode(pattern, item):
                totalprintcost += patternlength
                c = False
                break
        if not c:
            break


print(totalprintcost)
