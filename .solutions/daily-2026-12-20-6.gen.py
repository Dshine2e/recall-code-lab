import random

random.seed(20261206)
q = 200000
out = [str(q)]
for i in range(q):
    r = random.random()
    if i < 60000 or r < 0.45:
        out.append("TYPE " + random.choice("abcdefghijklmnopqrstuvwxyz0123456789"))
    elif r < 0.6:
        out.append("DEL")
    elif r < 0.85:
        out.append("UNDO")
    else:
        out.append("REDO")
print("\n".join(out))
