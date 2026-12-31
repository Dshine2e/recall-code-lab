import random

random.seed(2027010104)
m = 200000
print(m)
out = []
for i in range(m):
    if i % 2 == 0:
        a = random.randint(1, 700)
        b = random.randint(1, 700)
    else:
        a = random.randint(1, 10 ** 9)
        b = random.randint(1, 10 ** 9)
    while b == a:
        b = random.randint(1, 700)
    out.append(f"{a} {b}")
print("\n".join(out))
