import random

random.seed(7302026)
n = 200000
m = 20000
a = [random.randint(1, m) for _ in range(n)]
# 모든 작가가 반드시 나오도록 가운데쯤에 한 번씩 섞어 넣는다
perm = list(range(1, m + 1))
random.shuffle(perm)
start = 90000
a[start:start + m] = perm
print(n, m)
print(" ".join(map(str, a)))
