import random

random.seed(20261221)
n = 200000
print(n, 0)
print(" ".join(str(random.choice((999999999, 1000000000))) for _ in range(n)))
