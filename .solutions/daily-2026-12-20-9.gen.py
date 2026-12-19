import random

random.seed(20261209)
n = 2000
a = [random.choice("abc") for _ in range(n)]
b = a[:]
for _ in range(500):
    i = random.randrange(n - 1)
    b[i], b[i + 1] = b[i + 1], b[i]
for _ in range(100):
    b[random.randrange(n)] = random.choice("abc")
print("".join(a))
print("".join(b))
