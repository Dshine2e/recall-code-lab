import random
random.seed(202611297)
n, c = 200000, 1000
t = 0
rows = []
for i in range(n):
    t += random.randint(0, 3000)
    s = random.randint(1, 3100) if i < n - 5 else 10 ** 9
    rows.append(f"{min(t, 10**9)} {s}")
print(n, c)
print("\n".join(rows))
