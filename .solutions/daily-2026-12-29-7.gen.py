import random

random.seed(202612297)
n = 200000
q = 200000
p = "ACAC"
s = "".join(random.choice("AC") if random.random() < 0.7 else random.choice("GT") for _ in range(n))
print(s)
print(p)
print(q)
out = []
for _ in range(q):
    l = random.randint(1, n)
    r = random.randint(l, n)
    out.append(f"{l} {r}")
print("\n".join(out))
