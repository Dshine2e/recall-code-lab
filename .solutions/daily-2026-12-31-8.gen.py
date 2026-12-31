import random

random.seed(202612318)
n = 200000
days = sorted(random.sample(range(1, 1000000001), n))
print(n)
print(1, 1000000000)
print(20000, 999999999)
print(3000000, 1000000000)
print(" ".join(map(str, days)))
