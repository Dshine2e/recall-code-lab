import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    adj = [[] for _ in range(n + 1)]
    pos = 1
    for _ in range(n - 1):
        u, v, w = int(data[pos]), int(data[pos + 1]), int(data[pos + 2])
        pos += 3
        adj[u].append((v, w))
        adj[v].append((u, w))
    # 값은 (시너지 합, -짝 수) 를 한 정수로: 합 * K - 짝 수 (K 는 짝 수보다 충분히 큼)
    K = 1 << 20
    parent = [0] * (n + 1)
    pw = [0] * (n + 1)
    order = []
    seen = [False] * (n + 1)
    stack = [1]
    seen[1] = True
    while stack:
        v = stack.pop()
        order.append(v)
        for to, w in adj[v]:
            if not seen[to]:
                seen[to] = True
                parent[to] = v
                pw[to] = w
                stack.append(to)
    free = [0] * (n + 1)  # v 가 아직 짝이 없을 때 부분 트리의 가장 좋은 값
    best = [0] * (n + 1)  # v 의 부분 트리에서 가장 좋은 값
    gain = [None] * (n + 1)  # 자식 하나와 짝지을 때 더 얻는 값의 최댓값
    for v in reversed(order):
        b = free[v]
        if gain[v] is not None and free[v] + gain[v] > b:
            b = free[v] + gain[v]
        best[v] = b
        p = parent[v]
        if p:
            free[p] += b
            g = free[v] + pw[v] * K - 1 - b
            if gain[p] is None or g > gain[p]:
                gain[p] = g
    ans = best[1]
    pairs = (-ans) % K
    total = (ans + pairs) // K
    print(total)
    print(pairs)


main()
