import random
random.seed(24)
N = Q = 200000
out = [f"{N} {Q}"]
for _ in range(Q):
    if random.random() < 0.5:
        l, r = 1, N
    else:
        l = random.randint(1, N); r = random.randint(l, N)
    out.append(f"{l} {r} {random.randint(9000, 10000)}")
print('\n'.join(out))
