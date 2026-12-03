import random

random.seed(7120426)
N = M = K = 200000
print(N, M, K)
print(" ".join(str(random.randint(0, 100000)) for _ in range(N)))
lines = []
for j in range(M):
    if j < 1000:
        lines.append(f"1 {N} 100000")
    else:
        l = random.randint(1, N)
        r = random.randint(l, N)
        lines.append(f"{l} {r} {random.randint(1, 100000)}")
print("\n".join(lines))
qs = []
for t in range(K):
    if t < K // 2:
        qs.append(f"1 {M}")
    else:
        x = random.randint(1, M)
        y = random.randint(x, M)
        qs.append(f"{x} {y}")
print("\n".join(qs))
