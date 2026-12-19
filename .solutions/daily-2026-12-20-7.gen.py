import random

random.seed(20261207)
n = 200000
s = "".join(random.choice("ab") for _ in range(n))
p = "".join(random.choice("ab") for _ in range(1000))
print(s)
print(p)
