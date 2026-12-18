import random
random.seed(2026121908)
n = 200000
# 앞쪽 절반은 긴 사슬(깊이가 깊음), 나머지는 무작위로 붙이기
perm = list(range(1, n + 1))
rest = perm[1:]
random.shuffle(rest)
perm = [1] + rest
edges = []
for i in range(1, n):
    if i < n // 2:
        par = perm[i - 1]
    else:
        par = perm[random.randint(0, i - 1)]
    edges.append((par, perm[i]) if random.random() < 0.5 else (perm[i], par))
random.shuffle(edges)
print(n)
print(" ".join(str(random.randint(1, 3) if random.random() < 0.7 else random.randint(1, 10**9)) for _ in range(n)))
print("\n".join(f"{u} {v}" for u, v in edges))
