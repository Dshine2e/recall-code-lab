import random
random.seed(617)
n = 200000
k = 3
ts = []
cur = 1
for i in range(n):
    if random.random() < 0.001:
        cur += random.randint(1, 5000000)
    ts.append(cur)
ts[-1] = 10**9
print(n, k)
print("\n".join(f"{x} {random.choice('FFG')}" for x in ts))
