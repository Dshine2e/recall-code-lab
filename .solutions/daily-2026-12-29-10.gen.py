import random

random.seed(2026122910)
n = 200000
q = 200000
print(n, q)
ops = []
for i in range(q):
    if random.random() < 0.6:
        # 뒤쪽에 있는 책을 자주 꺼내 비용 합이 int 를 넘게
        x = random.randint(n - 1000, n) if random.random() < 0.5 else random.randint(1, n)
        ops.append(f"1 {x}")
    else:
        ops.append(f"2 {random.randint(1, n)}")
print("\n".join(ops))
