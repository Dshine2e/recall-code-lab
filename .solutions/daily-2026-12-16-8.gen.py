import random

random.seed(2026121608)
n = 200000
print(n)
print(*[random.randint(1, 10**9) for _ in range(n - 1)])
print(*[random.randint(1, 10**9) for _ in range(n - 1)])
print(*[random.randint(0, 10**8) for _ in range(n - 2)])
