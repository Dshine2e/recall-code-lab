import random

random.seed(5120526)
N = 200000
vals = []
for i in range(N):
    r = random.random()
    if r < 0.2:
        vals.append(999983)  # 큰 소수
    elif r < 0.4:
        vals.append(524288)  # 2^19
    elif r < 0.5:
        vals.append(1)
    else:
        vals.append(random.randint(1, 1000000))
vals[0] = 1000000
print(N)
print(" ".join(map(str, vals)))
