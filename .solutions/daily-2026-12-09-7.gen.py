import random

random.seed(202612097)
n, q = 200000, 200000
print(n, q)
h = [random.choice([0, 10 ** 9]) if random.random() < 0.7 else random.randint(0, 10 ** 9) for _ in range(n)]
print(" ".join(map(str, h)))
lines = [f"1 {n}", f"{n} 1"]
for _ in range(q - 2):
    lines.append(f"{random.randint(1, n)} {random.randint(1, n)}")
print("\n".join(lines))
