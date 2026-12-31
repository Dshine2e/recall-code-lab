import random

random.seed(202612315)
r, c = 400, 500
rows = []
for i in range(r):
    rows.append("".join(random.choice("1111222345678906") for _ in range(c)))
print(r, c)
print("\n".join(rows))
