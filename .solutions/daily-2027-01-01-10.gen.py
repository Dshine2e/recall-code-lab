import random

random.seed(2027010110)
n, m, k = 200, 200, 10
print(n, m, k)
for _ in range(n):
    print(" ".join(str(random.randint(-1000, 1000)) for _ in range(m)))
