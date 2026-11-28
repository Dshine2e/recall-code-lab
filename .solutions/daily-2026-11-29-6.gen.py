import random
random.seed(202611296)
n, k = 200000, 1000
a = [random.randint(1, k - 1) for _ in range(n)]
a[150000] = k
print(n, k)
print(" ".join(map(str, a)))
