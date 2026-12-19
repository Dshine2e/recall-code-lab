import random

random.seed(20261204)
n = 200000
vals = []
# 긴 연속 묶음 몇 개와 큰 무작위 수, 중복을 섞는다
vals += list(range(-1000000000, -1000000000 + 40000))
vals += list(range(999960001, 1000000001))
vals += list(range(5, 40005, 2))
while len(vals) < n:
    vals.append(random.randint(-1000000000, 1000000000))
vals = vals[:n - 20000] + random.sample(vals[:n - 20000], 20000)
random.shuffle(vals)
print(n)
print(" ".join(map(str, vals)))
