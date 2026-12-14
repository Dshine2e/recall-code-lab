import random

random.seed(2026121408)
n = 200000
q = 200000
# 앞쪽 절반은 긴 사슬(깊이가 깊어 재귀가 터지는 모양), 뒤쪽은 무작위로 붙인다
perm = list(range(2, n + 1))
random.shuffle(perm)
order = [1] + perm
edges = []
for i in range(1, n):
    if i < n // 2:
        p = order[i - 1]
    else:
        p = order[random.randint(max(0, i - 50), i - 1)]
    u, v = p, order[i]
    if random.random() < 0.5:
        u, v = v, u
    edges.append(f"{u} {v}")
random.shuffle(edges)
print(n)
print("\n".join(edges))
print(q)
print("\n".join(str(random.randint(1, n)) for _ in range(q)))
