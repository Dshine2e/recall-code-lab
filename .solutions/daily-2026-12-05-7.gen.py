import random

random.seed(7120526)
N = 200000
K = 70000
vals = []
for i in range(N):
    if i < 100000:
        vals.append(random.randint(1, 60000))
    else:
        vals.append(random.randint(1, 1000000000))
print(N, K)
print(" ".join(map(str, vals)))
