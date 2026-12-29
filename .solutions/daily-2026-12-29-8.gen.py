import random

random.seed(202612298)
n = 200000
D = 3
print(n, D)
perm = list(range(2, n + 1))
random.shuffle(perm)
nodes = [1] + perm
edges = []
for i in range(1, n):
    # 앞쪽 절반은 긴 사슬(깊이 약 10만), 나머지는 무작위로 붙임
    if i < n // 2:
        par = nodes[i - 1]
    else:
        par = nodes[random.randint(0, i - 1)]
    e = (par, nodes[i]) if random.random() < 0.5 else (nodes[i], par)
    edges.append(e)
random.shuffle(edges)
print("\n".join(f"{a} {b}" for a, b in edges))
