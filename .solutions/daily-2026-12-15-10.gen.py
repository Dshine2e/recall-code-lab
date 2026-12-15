import random

random.seed(2026121510)
n, target = 50, 9999
print(n, target)
for i in range(n):
    # 작은 액면가가 많아 모든 묶음이 목표 금액 안에 들어가 계산량이 가장 크고, 큰 액면가도 섞는다
    v = random.randint(2, 9) * 2 if i < 45 else random.randint(1000, 10000)
    print(v, 1000)
