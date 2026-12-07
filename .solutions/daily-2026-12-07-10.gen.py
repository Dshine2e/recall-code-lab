import random

random.seed(7120010)
n = 200000
# 대체로 올라가는 높이에 잡음을 섞어 올라가는 세 쌍 수가 32비트를 크게 넘게 함
h = []
for i in range(n):
    if i % 10 == 0:
        h.append(random.randint(0, 10**9))
    else:
        h.append(min(10**9, i * 5000 + random.randint(0, 20000)))
print(n)
print(" ".join(map(str, h)))
