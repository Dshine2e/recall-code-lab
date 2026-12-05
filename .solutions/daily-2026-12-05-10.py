import sys
import heapq

MOD = 1_000_000_007


def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    adj = [[] for _ in range(n + 1)]
    idx = 2
    for _ in range(m):
        a, b, w = int(data[idx]), int(data[idx + 1]), int(data[idx + 2])
        idx += 3
        adj[a].append((b, w))
        adj[b].append((a, w))
    INF = float("inf")
    dist = [INF] * (n + 1)
    ways = [0] * (n + 1)
    hops = [0] * (n + 1)
    dist[1] = 0
    ways[1] = 1
    pq = [(0, 1)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                ways[v] = ways[u]
                hops[v] = hops[u] + 1
                heapq.heappush(pq, (nd, v))
            elif nd == dist[v]:
                ways[v] = (ways[v] + ways[u]) % MOD
                if hops[u] + 1 < hops[v]:
                    hops[v] = hops[u] + 1
    if dist[n] == INF:
        print(-1)
    else:
        print(dist[n], ways[n], hops[n])


main()
