import random
random.seed(2026120107)
n = 200000
# 마지막 날이 가장 비싸고 앞은 거의 1원: 이익이 10^14 를 넘는다
p = [random.randint(1, 1000) for _ in range(n - 1)] + [10**9]
print(n)
print(" ".join(map(str, p)))
