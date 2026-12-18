import random
random.seed(2026121907)
n = 200000
ps = sorted(random.sample(range(0, 10**9 + 1), n))
cs = [random.randint(0, 1000) for _ in range(n)]
ps[0] = 0
ps[-1] = 10**9
cs[0] = cs[-1] = 1000
print(n)
print(*ps)
print(*cs)
q = 200000
print(q)
lines = []
for _ in range(q):
    l = random.randint(1, n); r = random.randint(l, n)
    if random.random() < 0.3:
        l, r = 1, n
    lines.append(f"{l} {r} {random.randint(1, n)}")
print("\n".join(lines))
