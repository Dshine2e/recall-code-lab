import random

random.seed(202612096)
n, m = 200000, 200000
cap = 5 * 10 ** 9
print(n, m, cap)
lines = []
for _ in range(m):
    a = random.randint(1, n - 1)
    b = random.randint(a + 1, min(n, a + 150000))
    lines.append(f"{a} {b} {random.randint(90000, 100000)}")
lines[0] = f"1 {n} 100000"
print("\n".join(lines))
