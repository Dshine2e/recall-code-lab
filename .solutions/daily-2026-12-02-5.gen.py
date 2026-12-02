import random

random.seed(5202612)
Q = 200000
names = ["".join(random.choice("abcdefghij") for _ in range(random.randint(1, 10))) for _ in range(3000)]
keys = [random.randint(1, 10**9) for _ in range(50000)]
lines = [str(Q)]
for _ in range(Q):
    r = random.random()
    if r < 0.4:
        lines.append(f"SET {random.choice(keys)} {random.choice(names)}")
    elif r < 0.55:
        lines.append(f"DEL {random.choice(keys)}")
    elif r < 0.75:
        lines.append(f"GET {random.choice(keys)}")
    else:
        lines.append(f"COUNT {random.choice(names)}")
print("\n".join(lines))
