import sys
from collections import deque

def main():
    lines = sys.stdin.read().split()
    r, c, p = int(lines[0]), int(lines[1]), int(lines[2])
    g = lines[3:3 + r]
    trap = [-1] * (r * c)   # -2 wall, -1 safe, else raised phase
    s = e = -1
    for i in range(r):
        for j in range(c):
            ch = g[i][j]
            k = i * c + j
            if ch == "#":
                trap[k] = -2
            elif ch.isdigit():
                trap[k] = int(ch)
            elif ch == "S":
                s = k
            elif ch == "E":
                e = k
    dist = [-1] * (r * c * p)
    dist[s * p] = 0
    dq = deque([s * p])
    while dq:
        st = dq.popleft()
        cell, ph = divmod(st, p)
        t = dist[st]
        if cell == e:
            print(t)
            return
        nph = (ph + 1) % p
        i, j = divmod(cell, c)
        for ni, nj in ((i, j), (i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)):
            if 0 <= ni < r and 0 <= nj < c:
                nc = ni * c + nj
                tr = trap[nc]
                if tr == -2 or tr == nph:
                    continue
                ns = nc * p + nph
                if dist[ns] < 0:
                    dist[ns] = t + 1
                    dq.append(ns)
    print(-1)

main()
