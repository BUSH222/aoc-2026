from itertools import permutations

with open("inputs/3_input.txt") as f:
    items = [k.strip() for k in f.readlines()]

squarecnt = 0


# data = '''
# #######
# #######
# #######
# #######
# #######
# #######
# #######
# '''

# items = [k.strip() for k in data.split("\n") if k.strip()]

treecoordinates = []

for x, row in enumerate(items):
    for y in range(len(row)):
        if row[y] == "#":
            treecoordinates.append((x, y))

dimensions = (len(items), len(items[0]))

# print(sorted(treecoordinates))
# print()


foundsquares = []

#

print(len(treecoordinates) ** 2)

for item in list(permutations(treecoordinates, 2)):
    # cnt += 1
    # if cnt % 10000 == 0:
    #     print(cnt / len(treecoordinates) ** 2 * 100, "%")
    validsquares = list(item)
    diffx, diffy = abs(item[1][0] - item[0][0]), abs(item[1][1] - item[0][1])
    validsquares.append((item[0][0] + diffy, item[0][1] + diffx))
    validsquares.append((item[1][0] + diffy, item[1][1] + diffx))
    valid = True
    for item in validsquares:
        if item[0] < 0 or item[0] >= dimensions[0] or item[1] < 0 or item[1] >= dimensions[1]:
            valid = False
            break
        if items[item[0]][item[1]] != "#":
            valid = False
            break
        if sorted(validsquares) in foundsquares:
            # check if the square wasnt found
            valid = False
            break
        # check if the square is a square using distances between corners like a degenerate
        distances = []
        for i in range(4):
            for j in range(4):
                if i != j:
                    distances.append(
                        (validsquares[i][0] - validsquares[j][0]) ** 2 + (validsquares[i][1] - validsquares[j][1]) ** 2
                    )
        if len(set(distances)) != 2:
            valid = False
            break
    if valid:
        foundsquares.append(sorted(validsquares))

print(len(foundsquares))
