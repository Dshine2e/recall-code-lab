# 도착 층에 갈 수 없게 막아 두어 모든 층을 다 돌게 만든다
import random

random.seed(2026122308)
M = 1000000
S = 1
T = M
A, B = 7, 3
blocked = set(random.sample(range(2, M), 199997))
blocked |= {M - A, M - 1 + B}
blocked.discard(S)
if (M // 2) not in blocked:
    blocked.add(M // 2)
blocked.discard(T)
bl = sorted(x for x in blocked if 1 <= x <= M and x != S and x != T)[:200000]
random.shuffle(bl)
print(M, S, T, A, B, len(bl))
print(" ".join(map(str, bl)))
