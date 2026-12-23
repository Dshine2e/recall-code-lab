import random
random.seed(99)
Q = 200000
out = [str(Q)]
for i in range(Q):
    if i == 0:
        out.append("1000000 1000000 0")
    else:
        n = random.randint(0, 1000000)
        m = random.randint(0, 1000000)
        if n + m == 0:
            n = 1
        out.append(f"{n} {m} {random.randint(0, 1000000) if random.random() < 0.3 else random.randint(0, 50)}")
print('\n'.join(out))
