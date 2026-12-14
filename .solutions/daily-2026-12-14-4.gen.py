import random

random.seed(2026121404)
n = 200000
print(n)
lines = []
for i in range(n):
    r = random.random()
    if r < 0.8:
        x, y = random.randint(-250, 250), random.randint(-250, 250)
    else:
        x, y = random.choice([-10**9, 10**9]) - random.randint(0, 100) * (1 if random.random() < 0.5 else -1), random.randint(-10**9, 10**9)
        x = max(-10**9, min(10**9, x))
    lines.append(f"{x} {y}")
print("\n".join(lines))
