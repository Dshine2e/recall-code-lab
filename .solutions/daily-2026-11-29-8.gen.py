import random
random.seed(202611298)
n = 300
print(n)
rows = []
for i in range(n):
    x1 = random.randint(0, 10 ** 9 - 1); x2 = random.randint(x1 + 1, 10 ** 9)
    y1 = random.randint(0, 10 ** 9 - 1); y2 = random.randint(y1 + 1, 10 ** 9)
    if i < n // 2:
        x1, x2 = 0, 10 ** 9
    rows.append(f"{x1} {y1} {x2} {y2}")
print("\n".join(rows))
