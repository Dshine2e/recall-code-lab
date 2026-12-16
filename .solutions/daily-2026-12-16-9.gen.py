import random

random.seed(2026121609)
n = 200000
# 대체로 오르면서 흔들리는 값: LIS 가 길고 개수가 매우 많아진다
a = [i // 3 * 5 + random.randint(-1000, 1000) for i in range(n)]
print(n)
print(*a)
