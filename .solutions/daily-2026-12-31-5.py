import sys
from collections import deque


def main():
    data = sys.stdin.read().split()
    r, c = int(data[0]), int(data[1])
    grid = data[2:2 + r]
    n = r * c
    jump = [0] * n
    for i in range(r):
        row = grid[i]
        for j in range(c):
            jump[i * c + j] = ord(row[j]) - 48
    dist = [-1] * n
    dist[0] = 0
    q = deque([0])
    while q:
        v = q.popleft()
        k = jump[v]
        if k == 0:
            continue
        y, x = divmod(v, c)
        nd = dist[v] + 1
        if y - k >= 0 and dist[v - k * c] < 0:
            dist[v - k * c] = nd
            q.append(v - k * c)
        if y + k < r and dist[v + k * c] < 0:
            dist[v + k * c] = nd
            q.append(v + k * c)
        if x - k >= 0 and dist[v - k] < 0:
            dist[v - k] = nd
            q.append(v - k)
        if x + k < c and dist[v + k] < 0:
            dist[v + k] = nd
            q.append(v + k)
    print(dist[n - 1])
    print(dist.count(-1))


main()
