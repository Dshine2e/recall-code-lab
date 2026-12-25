import random
random.seed(2026122604)
n = 200000
k = 1000
vals = [random.randint(1, 10**9) for _ in range(n // 2)]
vals += [v + k for v in vals[: n // 4]]
vals += [random.randint(10**9 - 2000, 10**9) for _ in range(n - len(vals))]
random.shuffle(vals)
print(n, k)
print(" ".join(map(str, vals)))
