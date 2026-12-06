import sys
from collections import deque


def main():
    data = sys.stdin.read().split()
    r, c = int(data[0]), int(data[1])
    g = data[2:2 + r]
    n = r * c
    wall = [False] * n
    start = end = -1
    for i in range(r):
        row = g[i]
        for j in range(c):
            ch = row[j]
            if ch == '#':
                wall[i * c + j] = True
            elif ch == 'S':
                start = i * c + j
            elif ch == 'E':
                end = i * c + j
    # 방향마다 그 칸에서 출발해 미끄러지면 멈추는 칸
    left = [0] * n
    right = [0] * n
    up = [0] * n
    down = [0] * n
    for i in range(r):
        base = i * c
        for j in range(c):
            v = base + j
            if wall[v]:
                continue
            left[v] = v if j == 0 or wall[v - 1] else left[v - 1]
        for j in range(c - 1, -1, -1):
            v = base + j
            if wall[v]:
                continue
            right[v] = v if j == c - 1 or wall[v + 1] else right[v + 1]
    for j in range(c):
        for i in range(r):
            v = i * c + j
            if wall[v]:
                continue
            up[v] = v if i == 0 or wall[v - c] else up[v - c]
        for i in range(r - 1, -1, -1):
            v = i * c + j
            if wall[v]:
                continue
            down[v] = v if i == r - 1 or wall[v + c] else down[v + c]
    dist = [-1] * n
    dist[start] = 0
    q = deque([start])
    while q:
        v = q.popleft()
        if v == end:
            break
        d = dist[v] + 1
        for w in (left[v], right[v], up[v], down[v]):
            if dist[w] < 0:
                dist[w] = d
                q.append(w)
    print(dist[end])


main()
