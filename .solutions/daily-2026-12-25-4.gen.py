import random
random.seed(20261225)
N = 1000000000
Q = 200000
lines = [f"{N} {Q}"]
for i in range(Q):
    if i % 2 == 0:
        r = random.choice([random.randint(1, N), random.randint(N // 2 - 3, N // 2 + 3), 1, N])
        c = random.choice([random.randint(1, N), random.randint(N // 2 - 3, N // 2 + 3), 1, N])
        lines.append(f"1 {r} {c}")
    else:
        x = random.choice([random.randint(1, N * N), N * N - random.randint(0, 20), random.randint(1, 4 * N)])
        lines.append(f"2 {x}")
print("\n".join(lines))
