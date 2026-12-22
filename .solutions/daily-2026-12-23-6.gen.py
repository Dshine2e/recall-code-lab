# 두 메뉴 모두 같은 가격이 아주 많아 답이 int 범위를 넘고, 합이 정확히 X 인 가격 묶음도 여럿 섞는다
import random

random.seed(2026122306)
N = M = 200000
X = 2000000000
a = [1000000000] * 120000 + [random.randint(1, 1000000000) for _ in range(N - 120000)]
b = [1000000000] * 120000 + [X - v for v in a[120000:150000]] + [random.randint(1, 1000000000) for _ in range(M - 150000)]
random.shuffle(a)
random.shuffle(b)
print(N, M, X)
print(" ".join(map(str, a)))
print(" ".join(map(str, b)))
