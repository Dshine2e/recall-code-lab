import random

random.seed(20261205)
n = 200000
k = 100000
s = "".join(random.choice("0123456789") for _ in range(n))
print(n, k)
print(s)
