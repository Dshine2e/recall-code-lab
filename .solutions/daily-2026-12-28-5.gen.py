import random

random.seed(202612285)
n = 200000
q = 200000
print(n, q)
print(" ".join(str(random.randint(1, 10**9)) for _ in range(n)))
ops = []
for _ in range(q):
    r = random.random()
    if r < 0.25:
        ops.append(f"{random.choice('LR')} {random.randint(1, 10**9)}")
    elif r < 0.5:
        ops.append(random.choice(["TL", "TR"]))
    elif r < 0.75:
        ops.append("FLIP")
    else:
        ops.append("ROT")
print("\n".join(ops))
