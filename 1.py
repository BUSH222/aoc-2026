from collections import Counter

import numpy as np

with open("inputs/1_input.txt") as f:
    items = f.readlines()

frequency = Counter(items).most_common()

most_common_3 = frequency[:3]
least_common_3 = frequency[-3:]

print(most_common_3)
print(least_common_3)

print(np.prod([int(x[0].strip()) for x in most_common_3]))

print(np.prod([int(x[0].strip()) for x in least_common_3]))
