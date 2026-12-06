import random

random.seed(20261206)
n = 200000
lines = [str(n)]
for i in range(n):
    if i % 3 == 0:
        c = random.randint(1, 1000000000)
    else:
        c = random.randint(1, 50)
    s = random.randint(0, 1000)
    lines.append(f"{c} {s}")
print("\n".join(lines))
