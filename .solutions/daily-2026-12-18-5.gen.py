import random
random.seed(202612185)
n, k = 200000, 1000
a = [random.randint(-10**9, 10**9) for _ in range(n)]
a[123456] = -10**9
a[123457] = 10**9
print(n, k)
print(" ".join(map(str, a)))
