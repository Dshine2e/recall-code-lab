import random
random.seed(1224)
N = M = 500
Q = 200000
out = [f"{N} {M}"]
for i in range(N):
    out.append(' '.join(str((1000000 if random.random() < 0.8 else random.randint(-1000000, 1000000))) for _ in range(M)))
out.append(str(Q))
for _ in range(Q):
    r1 = random.randint(1, N); r2 = random.randint(r1, N)
    c1 = random.randint(1, M); c2 = random.randint(c1, M)
    if random.random() < 0.1:
        r1, c1, r2, c2 = 1, 1, N, M
    out.append(f"{r1} {c1} {r2} {c2}")
print('\n'.join(out))
