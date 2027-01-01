import sys
from collections import deque
MOD = 1_000_000_007
data = sys.stdin.buffer.read().split()
n, m, s, t = int(data[0]), int(data[1]), int(data[2]), int(data[3])
adj = [[] for _ in range(n + 1)]
idx = 4
for _ in range(m):
    u, v = int(data[idx]), int(data[idx + 1])
    idx += 2
    adj[u].append(v)
    adj[v].append(u)
dist = [-1] * (n + 1)
ways = [0] * (n + 1)
dist[s] = 0
ways[s] = 1
q = deque([s])
while q:
    x = q.popleft()
    for y in adj[x]:
        if dist[y] == -1:
            dist[y] = dist[x] + 1
            ways[y] = ways[x]
            q.append(y)
        elif dist[y] == dist[x] + 1:
            ways[y] = (ways[y] + ways[x]) % MOD
if dist[t] == -1:
    print(-1)
else:
    print(dist[t], ways[t])
print(sum(1 for v in range(1, n + 1) if dist[v] == -1))
