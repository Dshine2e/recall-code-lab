import random

random.seed(202612226)
n = m = 200000
a = sorted(random.randint(0, 1000000000) for _ in range(n))
b = sorted(random.sample(range(0, 1000000001), m))
lines = [f"{n} {m}"]
lines += [f"{x} {random.choice((random.randint(0, 20000), 1000000000))}" for x in a]
lines += [f"{x} {random.randint(1, 3)}" for x in b]
print("\n".join(lines))
