import random

random.seed(7120007)
n = 200000
print(n)
lines = []
for i in range(n):
    if i % 50 == 0:
        l = random.randint(0, 10**9 - 1)
        r = random.randint(l + 1, min(10**9, l + 10**6))
    else:
        l = random.randint(0, 10**9 - 1)
        r = random.randint(l + 1, min(10**9, l + 5000))
    lines.append(f"{l} {r}")
print("\n".join(lines))
