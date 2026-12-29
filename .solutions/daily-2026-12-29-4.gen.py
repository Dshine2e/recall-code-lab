import random

random.seed(202612294)
q = 200000
vals = [random.randint(1, 1000000) for _ in range(q - 4)] + [1000000, 720720, 999983, 1]
random.shuffle(vals)
print(q)
print("\n".join(map(str, vals)))
