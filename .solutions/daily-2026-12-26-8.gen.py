import random
random.seed(2026122608)
n = 200000
a = []
for i in range(n):
    t = random.random()
    if t < 0.05:
        a.append(-1)
    elif t < 0.15:
        a.append(0)
    else:
        a.append(random.choice([10**9, random.randint(0, 10**9)]))
print(n)
print(" ".join(map(str, a)))
