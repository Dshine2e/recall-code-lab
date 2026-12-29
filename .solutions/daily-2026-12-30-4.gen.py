import random

random.seed(20261230)
n = 200000
ids = random.sample(range(1, 10**9 + 1), n)
lines = [str(n)]
for i in range(n):
    lines.append(f"{ids[i]} {random.randint(0, 1)} {random.randint(1, 100000)} {random.randint(1, 10**9)}")
print("\n".join(lines))
