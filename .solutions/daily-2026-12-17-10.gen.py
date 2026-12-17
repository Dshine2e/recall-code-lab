import random
random.seed(101217)
n = 200000
print(n)
pts = []
for i in range(n):
    if i < 2:
        pts.append((-10**9 if i == 0 else 10**9, -10**9 if i == 0 else 10**9))
    else:
        pts.append((random.randint(-10**9, 10**9), random.randint(-10**9, 10**9)))
print("\n".join(f"{x} {y}" for x, y in pts))
