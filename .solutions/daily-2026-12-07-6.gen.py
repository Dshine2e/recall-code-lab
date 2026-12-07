import random

random.seed(7120006)
n = 200000
cap = 10**9
# 정원을 꽉 채우는 단체와 작은 단체를 섞고, 탑승 횟수 합은 정확히 400,000
sizes = []
for i in range(n):
    if i % 3 == 0:
        sizes.append(random.randint(4 * 10**8, 10**9))
    else:
        sizes.append(random.randint(1, 3 * 10**8))
rides = [1] * n
extra = 200000
for _ in range(extra):
    rides[random.randrange(n)] += 1
print(n, cap)
print("\n".join(f"{s} {r}" for s, r in zip(sizes, rides)))
