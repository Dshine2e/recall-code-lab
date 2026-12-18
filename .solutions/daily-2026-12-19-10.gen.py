import random
random.seed(2026121910)
n = 200000
# 앞 절반은 커지는 산, 뒤 절반은 무작위(같은 값이 많이 나오게 범위 섞기)
a = [min(1000000, 1 + i * 10) for i in range(n // 2)]
a += [random.choice([random.randint(1, 1000000), random.randint(1, 5), 1000000]) for _ in range(n - n // 2)]
print(n)
print(*a)
