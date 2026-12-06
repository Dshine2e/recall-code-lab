import random

random.seed(7120612)
n = 10
slots = list(range(1, 41))
random.shuffle(slots)
lines = [str(n)]
for i in range(n):
    pool = slots[4 * i:4 * i + 4]
    lines.append("3")
    for _ in range(3):
        m = random.randint(1, 2)
        lines.append(" ".join(map(str, [m] + random.sample(pool, m))))
print("\n".join(lines))
