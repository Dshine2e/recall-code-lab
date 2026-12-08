import random

random.seed(2026120810)
n = 200000
h = []
# 같은 키가 길게 이어지는 구간, 계단, 무작위를 섞기
for i in range(n):
    r = i % 50000
    if i < 100000:
        h.append(7)
    elif i < 150000:
        h.append(10**9 - (r // 3))
    else:
        h.append(random.choice([random.randint(1, 10**9), random.randint(1, 5)]))
print(n)
print(" ".join(map(str, h)))
