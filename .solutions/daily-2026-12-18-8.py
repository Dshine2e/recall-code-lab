import sys
from collections import deque

MOD = 1_000_000_007


def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    adj = [[] for _ in range(n + 1)]
    idx = 2
    for _ in range(m):
        u, v = int(data[idx]), int(data[idx + 1])
        idx += 2
        adj[u].append(v)
        adj[v].append(u)
    color = [-1] * (n + 1)
    total = 0
    ways = 1
    for s in range(1, n + 1):
        if color[s] != -1:
            continue
        color[s] = 0
        cnt = [1, 0]
        dq = deque([s])
        while dq:
            u = dq.popleft()
            for v in adj[u]:
                if color[v] == -1:
                    color[v] = color[u] ^ 1
                    cnt[color[v]] += 1
                    dq.append(v)
                elif color[v] == color[u]:
                    print(-1)
                    return
        total += max(cnt)
        if cnt[0] == cnt[1]:
            ways = ways * 2 % MOD
    print(total)
    print(ways)


main()
