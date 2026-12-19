import random

random.seed(20261210)
n = 100000
k = 300
a = []
base = 500000000
for i in range(n):
    base += random.randint(-30000, 30000)
    base = min(max(base, 0), 1000000000)
    a.append(base)
print(n, k)
print(" ".join(map(str, a)))
