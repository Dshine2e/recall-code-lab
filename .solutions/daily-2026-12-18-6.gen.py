import random
random.seed(202612186)
n = m = 200000
def mk(cnt):
    pts = sorted(random.sample(range(0, 10**9 + 1), 2 * cnt))
    return [(pts[2 * i], pts[2 * i + 1]) for i in range(cnt)]
a, b = mk(n), mk(m)
out = [f"{n} {m} 1000"]
out += [f"{s} {e}" for s, e in a]
out += [f"{s} {e}" for s, e in b]
print("\n".join(out))
