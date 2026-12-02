import random

random.seed(9202612)
R = C = 50
P = 50
g = [["#"] * C for _ in range(R)]
for i in range(1, R - 1):
    for j in range(1, C - 1):
        x = random.random()
        g[i][j] = "B" if x < 0.35 else ("O" if x < 0.40 else ("#" if x < 0.42 else "."))
g[25][25] = "R"
# 전체 이동 횟수를 정확히 50,000 으로 맞춘다
tokens = []
total = 0
while total < 50000:
    t = min(random.randint(1, 39), 50000 - total)
    total += t
    d = random.choice("UDLR")
    tokens.append(d if t == 1 else f"{d}{t}")
cmd = "".join(tokens)
assert len(cmd) <= 10000
print(R, C, P)
print("\n".join("".join(row) for row in g))
print(cmd)
