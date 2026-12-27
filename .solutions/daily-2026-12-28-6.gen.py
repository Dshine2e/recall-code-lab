import random

random.seed(202612286)
n = 200000
k = 1000
xs = random.sample(range(-2 * 10**9, 2 * 10**9 + 1), n)
types = list(range(1, k + 1)) + [random.randint(1, k) for _ in range(n - k)]
random.shuffle(types)
print(n, k)
print("\n".join(f"{x} {t}" for x, t in zip(xs, types)))
