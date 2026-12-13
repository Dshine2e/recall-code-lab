import random

random.seed(202612139)
q = 200000
out = [str(q)]
for i in range(q):
    if i == 0:
        n = 1000000
    else:
        n = random.randint(1, 1000000)
    r = random.random()
    if r < 0.3:
        k = random.randint(0, min(n, 5))
    elif r < 0.4:
        k = n - random.randint(0, min(n, 2))
    else:
        k = random.randint(0, n)
    out.append(f"{n} {k}")
print("\n".join(out))
