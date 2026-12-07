import random

random.seed(20261207)
h, w = 400, 500
rows = []
for i in range(h):
    row = []
    for j in range(w):
        row.append("#" if random.random() < 0.2 else ".")
    rows.append(row)
rows[200][250] = "S"
cmds = []
for _ in range(200000):
    x = random.random()
    if x < 0.6:
        cmds.append("F")
    elif x < 0.75:
        cmds.append("B")
    elif x < 0.875:
        cmds.append("L")
    else:
        cmds.append("R")
print(h, w)
for row in rows:
    print("".join(row))
print("".join(cmds))
