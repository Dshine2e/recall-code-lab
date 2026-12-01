import random
random.seed(2026120110)
n = 36
print(n)
print(" ".join(str(random.randint(1, 10**9)) for _ in range(n)))
