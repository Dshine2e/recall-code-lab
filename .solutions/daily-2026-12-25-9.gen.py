import random
random.seed(202612259)
N = 200000
lines = []
orders = []
for k in range(1, N + 1):
    r = random.random()
    if orders and r < 0.2:
        lines.append(f"C {random.choice(orders)}")
    elif k < N // 2:
        # 앞 절반: 가격대가 겹치지 않게 쌓아 두어 장부를 크게 만든다
        if random.random() < 0.5:
            lines.append(f"B {random.randint(1, 499999)} {random.randint(1, 10000)}")
        else:
            lines.append(f"S {random.randint(500001, 1000000)} {random.randint(1, 10000)}")
        orders.append(k)
    else:
        # 뒤 절반: 큰 주문이 맞은편을 여러 개씩 쓸어 간다
        if random.random() < 0.5:
            lines.append(f"B {random.randint(500000, 1000000)} {random.randint(1, 10000)}")
        else:
            lines.append(f"S {random.randint(1, 500000)} {random.randint(1, 10000)}")
        orders.append(k)
print(N)
print("\n".join(lines))
