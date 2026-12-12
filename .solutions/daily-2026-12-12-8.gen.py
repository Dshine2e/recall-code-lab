import random

random.seed(12128)
n = 200000
# 앞쪽 절반은 계속 오르는 산, 뒤쪽은 무작위와 같은 값이 섞인 구간이라 총합이 10^10 근처까지 커진다
half = n // 2
a = [i + 1 for i in range(half)] + [random.randint(1, 3) for _ in range(n - half)]
print(n)
print(" ".join(map(str, a)))
