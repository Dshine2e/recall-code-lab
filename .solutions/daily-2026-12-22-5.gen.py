import random

random.seed(202612225)
q = 200000
lines = []
for i in range(q):
    if i < 100000 or random.random() < 0.4:
        lines.append(f"1 {random.randint(0, 1000000000)}")
    else:
        lines.append(random.choice(("2", "3")))
print(q)
print("\n".join(lines))
