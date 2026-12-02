import random

random.seed(6202612)
N = 200000
vals = random.sample(range(1, 10**9 + 1), N)
# 앞쪽에 붙는 책이 많도록 대체로 줄어드는 순서를 섞는다
vals.sort(reverse=True)
for _ in range(N // 3):
    i, j = random.randrange(N), random.randrange(N)
    vals[i], vals[j] = vals[j], vals[i]
print(N)
print(" ".join(map(str, vals)))
