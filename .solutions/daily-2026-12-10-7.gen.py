import random
random.seed(71210)
n, k = 200000, 50
# 값 범위가 넓고, 종류가 적은 구간과 많은 구간이 섞이게
vals = [random.randint(1, 1000000000) for _ in range(3000)]
a = []
while len(a) < n:
    m = random.randint(1, 80)
    pool = random.sample(vals, m)
    for _ in range(random.randint(100, 3000)):
        a.append(random.choice(pool))
a = a[:n]
print(n, k)
print(*a)
