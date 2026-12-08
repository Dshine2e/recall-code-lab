import random

random.seed(202612085)
n, q = 200000, 200000
print(n, q)
print(" ".join(str(random.randint(1, 10**9)) for _ in range(n)))
cmds = []
for _ in range(q):
    r = random.random()
    if r < 0.4:
        cmds.append("SWAP")
    elif r < 0.6:
        cmds.append("RIDE")
    elif r < 0.7:
        cmds.append("QUIT")
    elif r < 0.85:
        cmds.append("JOIN " + str(random.randint(1, 10**9)))
    else:
        cmds.append("VIP " + str(random.randint(1, 10**9)))
print("\n".join(cmds))
