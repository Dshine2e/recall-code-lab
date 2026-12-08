import random

random.seed(202612089)
n = 200000
print(n)
print(" ".join(str(random.randint(0, 1000)) for _ in range(n)))
perm = list(range(1, n + 1))
random.shuffle(perm)
edges = []
# 앞쪽 절반은 긴 사슬(깊은 트리), 나머지는 무작위로 붙이기
half = n // 2
for i in range(1, half):
    edges.append((perm[i - 1], perm[i], random.randint(1, 1000)))
for i in range(half, n):
    edges.append((perm[random.randint(0, i - 1)], perm[i], random.randint(1, 1000)))
random.shuffle(edges)
for a, b, w in edges:
    if random.random() < 0.5:
        a, b = b, a
    print(a, b, w)
