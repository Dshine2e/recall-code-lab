import sys
import heapq

def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    adj = [[] for _ in range(n + 1)]
    pos = 2
    for _ in range(m):
        u, v, s, p, d = map(int, data[pos:pos + 5])
        pos += 5
        adj[u].append((v, s, p, d))
        adj[v].append((u, s, p, d))
    INF = float("inf")
    dist = [INF] * (n + 1)
    dist[1] = 0
    pq = [(0, 1)]
    while pq:
        t, u = heapq.heappop(pq)
        if t > dist[u]:
            continue
        for v, s, p, d in adj[u]:
            if t <= s:
                dep = s
            else:
                dep = s + (t - s + p - 1) // p * p
            arr = dep + d
            if arr < dist[v]:
                dist[v] = arr
                heapq.heappush(pq, (arr, v))
    print(" ".join(str(x) if x != INF else "-1" for x in dist[1:]))

main()
