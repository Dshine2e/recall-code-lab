import random

random.seed(202612136)
n = 200000
a = [random.randint(1, 10**9) for _ in range(n)]
# 가끔 큰 값을 넣어 짧은 구간이 생기게 한다
s = 5 * 10**9
print(n, s)
print(" ".join(map(str, a)))
