import random
random.seed(202611295)
q = 200000
print(q)
out = []
for i in range(q):
    r = random.random()
    if i < 100000 and r < 0.6 or i >= 100000 and r < 0.3:
        out.append("T " + random.choice("abcdefghijklmnopqrstuvwxyz"))
    elif r < 0.7:
        out.append("B")
    elif r < 0.9:
        out.append("U")
    else:
        out.append("R")
print("\n".join(out))
