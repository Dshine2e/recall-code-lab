import random

random.seed(10)
r = c = 100
k = 100
print(r, c, k)
for i in range(r):
    row = []
    for j in range(c):
        corner = (i, j) in ((0, 0), (r - 1, c - 1))
        row.append("#" if not corner and random.random() < 0.05 else str(random.randint(0, 9)))
    print("".join(row))
