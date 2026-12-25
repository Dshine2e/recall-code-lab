import random
random.seed(2026122609)
n = 16
print(n)
for i in range(n + 1):
    print(" ".join("0" if i == j else str(random.choice([random.randint(1, 1000000), 1000000, 7])) for j in range(n + 1)))
for i in range(1, n + 1):
    # 번호가 작은 지점 몇 개만 먼저 들르게 해서 순환이 생기지 않게 한다
    k = 1 if i in (5, 11) else 0
    req = random.sample(range(1, i), k) if i > 1 else []
    print(len(req), *req)
