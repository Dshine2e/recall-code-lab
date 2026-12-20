import sys
from collections import deque


def main():
    data = sys.stdin.buffer.read().split()
    r, c, d = int(data[0]), int(data[1]), int(data[2])
    h = list(map(int, data[3:3 + r * c]))
    dist = [-1] * (r * c)
    dist[0] = 0
    q = deque([0])
    reach = 1
    while q:
        v = q.popleft()
        i, j = divmod(v, c)
        hv = h[v]
        nd = dist[v] + 1
        for ok, u in ((i > 0, v - c), (i < r - 1, v + c), (j > 0, v - 1), (j < c - 1, v + 1)):
            if ok and dist[u] < 0 and abs(h[u] - hv) <= d:
                dist[u] = nd
                reach += 1
                q.append(u)
    print(dist[r * c - 1])
    print(reach)


main()
