import random

random.seed(202612287)
n = 200000
q = 200000
xs = random.sample(range(-10**9, 10**9 + 1), n)
print(n, q)
print(" ".join(map(str, xs)))
qs = []
for _ in range(q):
    r = random.random()
    if r < 0.3:
        qs.append(random.choice(xs))
    elif r < 0.4:
        qs.append(random.choice([-10**9, 10**9]))
    else:
        qs.append(random.randint(-10**9, 10**9))
print(" ".join(map(str, qs)))
