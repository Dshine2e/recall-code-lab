import sys
from collections import deque


def main():
    data = sys.stdin.buffer.read().split()
    m, s, t, a, b, k = map(int, data[:6])
    dist = [-1] * (m + 1)
    for x in data[6:6 + k]:
        dist[int(x)] = -2  # 멈출 수 없는 층
    dist[s] = 0
    dq = deque([s])
    while dq:
        u = dq.popleft()
        if u == t:
            break
        d = dist[u] + 1
        for v in (u + a, u - b, u * 2):
            if 1 <= v <= m and dist[v] == -1:
                dist[v] = d
                dq.append(v)
    print(dist[t])


main()
