# N = Q = 100,000, 값은 양 끝 범위까지 섞고 질의는 넓은 구간 위주로 낸다
import random

random.seed(2026122309)
N = Q = 100000
L = 10 ** 9
a = [random.randint(-L, L) for _ in range(N)]
lines = [f"{N} {Q}", " ".join(map(str, a))]
for i in range(Q):
    if i % 2 == 0:
        lines.append(f"1 {random.randint(1, N)} {random.randint(-L, L)}")
    else:
        l = random.randint(1, 1000)
        r = random.randint(N - 1000, N)
        if random.random() < 0.3:
            l = random.randint(1, N)
            r = random.randint(l, N)
        lines.append(f"2 {l} {r}")
print("\n".join(lines))
