import sys
from collections import deque

def main():
    data = sys.stdin.buffer.read().split()
    n, m, s, t = int(data[0]), int(data[1]), int(data[2]), int(data[3])
    pos = 4
    lines = []
    at = [[] for _ in range(n + 1)]
    for j in range(m):
        k = int(data[pos])
        pos += 1
        st = [int(x) for x in data[pos:pos + k]]
        pos += k
        lines.append(st)
        for v in st:
            at[v].append(j)
    if s == t:
        print(0)
        return
    seen_st = [False] * (n + 1)
    dist = [-1] * m
    seen_st[s] = True
    q = deque()
    for j in at[s]:
        dist[j] = 1
        q.append(j)
    while q:
        j = q.popleft()
        for v in lines[j]:
            if seen_st[v]:
                continue
            if v == t:
                print(dist[j])
                return
            seen_st[v] = True
            for nj in at[v]:
                if dist[nj] == -1:
                    dist[nj] = dist[j] + 1
                    q.append(nj)
    print(-1)

main()
