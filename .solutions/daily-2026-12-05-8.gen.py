import random

random.seed(8120526)
N = 200000
K = 3
print(N, K)
out = []
for i in range(N):
    if i < 5:
        out.append("0 1000000000")
    else:
        l = random.randint(0, 1000000000)
        r = min(1000000000, l + random.randint(0, 20000000))
        out.append(f"{l} {r}")
print("\n".join(out))
