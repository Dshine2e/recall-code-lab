import random

random.seed(712005)
q = 200000
ids = [random.randint(1, 10**9) for _ in range(3000)]
lines = []
for i in range(q):
    x = random.random()
    if x < 0.5:
        lines.append(f"1 {random.choice(ids)} {random.randint(1, 10**9)}")
    elif x < 0.7:
        lines.append(f"2 {random.choice(ids)}")
    elif x < 0.85:
        lines.append("3")
    else:
        lines.append("4")
print(q)
print("\n".join(lines))
