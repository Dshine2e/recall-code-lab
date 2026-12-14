import random

random.seed(2026121409)
m = 10**9
q = 5000
names = []
for i in range(3000):
    s = ""
    x = i
    for _ in range(10):
        s += chr(ord('a') + x % 26)
        x //= 26
    names.append(s)
cmds = []
alive = []
# 앞부분: 작은 블록을 계속 붙여 목록을 길게 만든다(할당마다 목록 전체를 훑게 됨)
for i in range(2500):
    cmds.append(f"ALLOC {names[i]} {random.randint(1, 300000)}")
    alive.append(names[i])
nxt = 2500
while len(cmds) < q:
    r = random.random()
    if r < 0.35 and alive:
        nm = alive.pop(random.randrange(len(alive)))
        cmds.append(f"FREE {nm}")
    elif r < 0.75:
        if nxt < len(names):
            nm = names[nxt]
            nxt += 1
        else:
            nm = random.choice(names)
        size = random.choice([random.randint(1, 1000), random.randint(300000, 2000000), random.randint(10**8, 6 * 10**8)])
        cmds.append(f"ALLOC {nm} {size}")
        alive.append(nm)
    elif r < 0.8:
        cmds.append("COMPACT")
    else:
        cmds.append("QUERY")
print(m, q)
print("\n".join(cmds))
