import random

random.seed(121210)
n = q = 100000
perm = list(range(1, n + 1))
random.shuffle(perm)
out = [str(n)]
# 앞쪽 절반은 긴 일자 줄기(깊이 5만), 나머지는 줄기와 앞선 정점에 무작위로 매단 가지
for v in range(2, n + 1):
    p = v - 1 if v <= n // 2 else random.randint(max(1, v - 3000), v - 1)
    out.append(f"{perm[v - 1]} {perm[p - 1]}")
out.append(str(q))
for _ in range(q):
    out.append(" ".join(str(random.randint(1, n)) for _ in range(4)))
print("\n".join(out))
