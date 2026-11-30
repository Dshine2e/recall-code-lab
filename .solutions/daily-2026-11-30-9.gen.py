import random
random.seed(2026113009)
n, q = 200000, 200000
s = "".join(random.choice("()") for _ in range(n))
lines = [f"{n} {q}", s]
for k in range(q):
    if k % 2 == 0:
        lines.append(f"1 {random.randint(1, n)}")
    else:
        l = random.randint(1, 10)
        r = random.randint(n - 10, n)
        lines.append(f"2 {l} {r}")
print("\n".join(lines))
