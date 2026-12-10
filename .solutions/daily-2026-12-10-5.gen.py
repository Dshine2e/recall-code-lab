import random
random.seed(1210)
n = 200000
h = [random.randint(1, 1000000000) for _ in range(n)]
h[0] = h[-1] = 1000000000
h[1:n - 1] = sorted(h[1:n - 1])[:n // 2][::-1] + sorted(h[1:n - 1])[:n - 2 - n // 2]
print(n)
print(*h)
