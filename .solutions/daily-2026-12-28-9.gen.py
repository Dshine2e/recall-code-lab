import random

random.seed(202612289)
n = 200000
q = 200000
print(n, q)
ops = []
for i in range(q):
    if random.random() < 0.995:
        # 선호가 한 곳에 몰려 긴 사슬과 한 바퀴 돌기가 생기고 걸음 합이 int 를 넘는다
        ops.append(f"1 {n // 2 if random.random() < 0.8 else random.randint(1, n)}")
    else:
        l = random.randint(1, n)
        r = random.randint(l, min(n, l + random.randint(0, 100)))
        ops.append(f"2 {l} {r}")
print("\n".join(ops))
