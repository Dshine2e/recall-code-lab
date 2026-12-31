import random

random.seed(2027010109)
n = 300
print(n)
print(" ".join(str(random.randint(1, 10 ** 6)) for _ in range(n)))
