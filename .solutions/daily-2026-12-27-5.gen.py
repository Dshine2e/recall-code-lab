# 최대 크기: N = M = K = 200,000, 값은 10^9 근처라 합이 int 범위를 넘는다
import random
random.seed(5272026)
n = m = k = 200000
print(n, m, k)
print(' '.join(str(random.randint(999000000, 1000000000)) for _ in range(n)))
print(' '.join(str(random.randint(999000000, 1000000000)) for _ in range(m)))
