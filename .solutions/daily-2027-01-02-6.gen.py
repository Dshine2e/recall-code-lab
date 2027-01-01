import random

random.seed(2027010206)
n = 200000
d = 1000000
print(n, d)
print(' '.join(str(random.randint(1, 10 ** 9)) if i % 2 else str(random.randint(1, 1000)) for i in range(n)))
