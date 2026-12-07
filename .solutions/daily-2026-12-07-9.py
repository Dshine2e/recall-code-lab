import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    t = [0] + [int(x) for x in data[2:2 + n]]
    adj = [[] for _ in range(n + 1)]
    indeg = [0] * (n + 1)
    p = 2 + n
    for _ in range(m):
        a, b = int(data[p]), int(data[p + 1])
        p += 2
        adj[a].append(b)
        indeg[b] += 1
    order = [v for v in range(1, n + 1) if indeg[v] == 0]
    head = 0
    start = [0] * (n + 1)
    while head < len(order):
        v = order[head]
        head += 1
        fin = start[v] + t[v]
        for w in adj[v]:
            if start[w] < fin:
                start[w] = fin
            indeg[w] -= 1
            if indeg[w] == 0:
                order.append(w)
    if len(order) < n:
        print(-1, n - len(order))
        return
    total = max(start[v] + t[v] for v in range(1, n + 1))
    # tail[v] = v 를 시작한 순간부터 모든 뒤따르는 작업이 끝날 때까지 걸리는 가장 긴 시간
    tail = [0] * (n + 1)
    for v in reversed(order):
        best = 0
        for w in adj[v]:
            if tail[w] > best:
                best = tail[w]
        tail[v] = t[v] + best
    crit = [v for v in range(1, n + 1) if start[v] + tail[v] == total]
    sys.stdout.write(f"{total}\n{len(crit)}\n{' '.join(map(str, crit))}\n")


main()
