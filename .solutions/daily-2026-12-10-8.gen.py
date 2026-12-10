import random
random.seed(81210)
n = 200000
print(n)
out = []
for i in range(n):
    if i % 1000 == 0:
        l = random.randint(0, 1000)
        r = random.randint(999999000, 1000000000)
    else:
        l = random.randint(0, 999999999)
        r = min(1000000000, l + random.randint(1, random.choice([100, 100000, 100000000])))
    out.append(f"{l} {r}")
print('\n'.join(out))
