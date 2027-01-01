import random

random.seed(2027010205)
n = 200000
print(n)
print(' '.join(str(random.randint(10 ** 9 - 1000, 10 ** 9)) for _ in range(n)))
