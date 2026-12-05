import random

random.seed(9120526)
N = 200000
vals = []
for i in range(N):
    r = random.random()
    if r < 0.5:
        vals.append(i * 4000 + random.randint(0, 6000))  # 대체로 오르지만 이웃끼리 엇갈림
    else:
        vals.append(random.randint(1, 1000000000))
vals = [min(max(v, 1), 1000000000) for v in vals]
print(N)
print(" ".join(map(str, vals)))
