import random

random.seed(202612088)
n = 100000
# 긴 사슬: 노선 j 는 역 j*2+1 .. j*2+3 을 잇고, 나머지는 무작위 짧은 노선
lines = []
total = 0
v = 1
while v + 2 <= n and total + 3 <= 120000:
    lines.append([v, v + 1, v + 2])
    total += 3
    v += 2
while total < 200000:
    k = min(random.randint(2, 4), 200000 - total)
    if k < 2:
        break
    # 사슬을 건너뛰지 못하게 같은 구역 안에서만
    base = random.randint(1, n - 10)
    st = random.sample(range(base, base + 10), k)
    lines.append(st)
    total += k
random.shuffle(lines)
print(n, len(lines), 1, n - 1)
for st in lines:
    print(len(st), *st)
