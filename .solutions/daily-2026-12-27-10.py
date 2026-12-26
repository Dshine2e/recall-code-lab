import sys, heapq
data = sys.stdin.buffer.read().split()
n, m = int(data[0]), int(data[1])
adj = [[] for _ in range(n + 1)]
pos = 2
for _ in range(m):
    u, v, d, h = int(data[pos]), int(data[pos + 1]), int(data[pos + 2]), int(data[pos + 3])
    pos += 4
    adj[u].append((v, d, h))
    adj[v].append((u, d, h))
INF = float('inf')
# 1단계: 지나온 길의 가장 큰 경사를 거리로 두는 다익스트라
steep = [INF] * (n + 1)
steep[1] = -1
pq = [(-1, 1)]
while pq:
    c, u = heapq.heappop(pq)
    if c > steep[u]:
        continue
    for v, d, h in adj[u]:
        nc = max(c, h)
        if nc < steep[v]:
            steep[v] = nc
            heapq.heappush(pq, (nc, v))
if steep[n] == INF:
    print(-1)
    sys.exit()
B = steep[n]
# 2단계: 경사가 B 이하인 길만 쓰는 보통 다익스트라
dist = [INF] * (n + 1)
dist[1] = 0
pq = [(0, 1)]
while pq:
    c, u = heapq.heappop(pq)
    if c > dist[u]:
        continue
    for v, d, h in adj[u]:
        if h <= B and c + d < dist[v]:
            dist[v] = c + d
            heapq.heappush(pq, (c + d, v))
print(B, dist[n])
