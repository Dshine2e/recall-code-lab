import random
random.seed(20261217)
q = 200000
xs = [1000000, 1] + [random.randint(1, 1000000) for _ in range(q - 2)]
print(q)
print(" ".join(map(str, xs)))
