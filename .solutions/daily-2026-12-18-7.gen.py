import random
random.seed(202612187)
n = q = 200000
a = [random.randint(1, 10**9) for _ in range(n)]
lines = [f"{n} {q}", " ".join(map(str, a))]
for _ in range(q):
    x, y = sorted((random.randint(1, 10**9), random.randint(1, 10**9)))
    lines.append(f"{x} {y}")
print("\n".join(lines))
