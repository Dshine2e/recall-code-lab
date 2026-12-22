# 1000×1000 지도를 지그재그로 훑는 명령 200,000개. 지나는 칸의 절반에 먹이가 있어 몸이 10만 칸 가까이 길어진다
import random

random.seed(2026122305)
H = W = 1000
L = 200000
g = [["*" if (i * W + j) % 2 == 1 else "." for j in range(W)] for i in range(H)]
g[0][0] = "S"
cmd = []
row = 0
while len(cmd) < L:
    cmd.extend(("R" if row % 2 == 0 else "L") * (W - 1))
    cmd.append("D")
    row += 1
cmd = cmd[:L]
print(H, W)
print("\n".join("".join(r) for r in g))
print("".join(cmd))
