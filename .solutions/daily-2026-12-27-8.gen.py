# 최대 크기: 돌 200,000 개, 대부분 짧게만 뛸 수 있어 점프 수가 많고 가끔 멀리 뛰는 돌과 10^9 이 섞인다
import random
random.seed(8122027)
n = 200000
a = [random.randint(1, 3) for _ in range(n)]
for i in range(0, n, 997):
    a[i] = random.randint(50, 500)
a[n // 2] = 1000000000
print(n)
print(' '.join(map(str, a[:n])))
