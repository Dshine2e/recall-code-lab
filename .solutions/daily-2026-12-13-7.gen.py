import random

random.seed(202612137)
n = q = 200000
a = [random.randint(1, 10**9) for _ in range(n)]
total = sum(a)
bs = []
for i in range(q):
    r = random.random()
    if r < 0.1:
        bs.append(random.randint(0, 10**15))
    else:
        bs.append(random.randint(0, total))
print(n, q)
print(" ".join(map(str, a)))
print("\n".join(map(str, bs)))
