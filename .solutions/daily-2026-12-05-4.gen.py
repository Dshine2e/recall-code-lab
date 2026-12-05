import random

random.seed(20261205)
N = 200000
vals = []
for i in range(N):
    r = random.random()
    if r < 0.3:
        vals.append(random.randint(1, 5))
    elif r < 0.6:
        vals.append(1000000 - i % 1000)
    else:
        vals.append(random.randint(1, 1000000))
print(N)
print(" ".join(map(str, vals)))
