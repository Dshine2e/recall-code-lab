import random

random.seed(20261213)
n = q = 200000
out = [f"{n} {q}"]
for i in range(q):
    r = random.random()
    if r < 0.15:
        out.append(f"R {random.randint(1, 10**9)}")
    elif r < 0.3:
        out.append(f"L {random.randint(1, 10**9)}")
    elif r < 0.6:
        out.append(f"P {random.randint(1, 10**9)}")
    elif r < 0.7:
        out.append("T")
    elif r < 0.85:
        out.append(f"S {random.randint(0, 10**9)}")
    else:
        out.append(f"X {random.randint(0, 10**9)} {random.randint(0, 10**9)}")
print("\n".join(out))
