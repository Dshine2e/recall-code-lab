import random
random.seed(88)
N = 200000
Q = 200000
perm = list(range(2, N + 1))
random.shuffle(perm)
order = [1] + perm
par = [0] * (N + 1)
for k in range(1, N):
    v = order[k]
    if k < N // 2:
        par[v] = order[k - 1]          # 긴 사슬
    else:
        par[v] = order[random.randint(0, k - 1)]
print(N)
print(' '.join(str(par[i]) for i in range(2, N + 1)))
print(Q)
out = []
for _ in range(Q):
    if random.random() < 0.5:
        a, b = sorted(random.sample(range(N // 2), 2))
        u, v = order[a], order[b]
        if random.random() < 0.5:
            u, v = v, u
    else:
        u, v = random.randint(1, N), random.randint(1, N)
    out.append(f"{u} {v}")
print('\n'.join(out))
