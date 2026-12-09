import random

random.seed(202612099)
n = 200000
k = n * (n - 1) // 2 * 3 // 5
a = [random.randint(1, 10 ** 9) for _ in range(n)]
for i in range(0, n, 7):
    a[i] = 500000000
print(n, k)
print(" ".join(map(str, a)))
