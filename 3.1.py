from itertools import combinations

with open("inputs/3_input.txt") as f:
    items = [k.strip() for k in f.readlines()]

squarecnt = 0


# data = '''
# #####
# #####
# #####
# #####
# #####
# '''

# items = [k.strip() for k in data.split("\n") if k.strip()]

for i, row in enumerate(items):
    treeindices = []
    for i_ in range(len(row)):
        if row[i_] == "#":
            treeindices.append(i_)

    for item in list(combinations(treeindices, 2)):
        length = item[1] - item[0]
        if i + length >= len(items):
            continue
        if items[i + length][item[0]] == "#" and items[i + length][item[1]] == "#":
            squarecnt += 1


print(squarecnt)
