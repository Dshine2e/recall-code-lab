import random

random.seed(202612299)
n = 200000
m = 200000
X = 10**9
perm = list(range(1, n + 1))
random.shuffle(perm)
T = perm[0]
main = n - 1000  # 앞쪽은 목표에서 닿는 DAG, 뒤쪽 1000개는 닿지 않는 고리
edges = []
for i in range(1, main):
    # 대부분은 바로 앞 몇 칸에서 받아 긴 사슬이 생기게
    j = i - random.randint(1, 3) if i > 3 and random.random() < 0.7 else random.randint(0, i - 1)
    edges.append((perm[j], perm[i], random.randint(1, 10**9)))
rest = perm[main:]
for k in range(len(rest)):
    edges.append((rest[k], rest[(k + 1) % len(rest)], random.randint(1, 10**9)))
    edges.append((rest[k], perm[random.randint(1, main - 1)], random.randint(1, 10**9)))
while len(edges) < m:
    i = random.randint(1, main - 1)
    j = random.randint(0, i - 1)
    edges.append((perm[j], perm[i], random.randint(1, 10**9)))
edges = edges[:m]
random.shuffle(edges)
print(n, m, T, X)
print("\n".join(f"{a} {b} {c}" for a, b, c in edges))
