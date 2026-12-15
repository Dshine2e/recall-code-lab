import random

random.seed(2026121505)
n = 200000
# 앞쪽은 줄어드는 높이를 길게 두어 스택이 깊어지게 하고, 나머지는 무작위
h = [10**9 - i for i in range(n // 2)] + [random.randint(1, 10**9) for _ in range(n - n // 2)]
print(n)
print(" ".join(map(str, h)))
