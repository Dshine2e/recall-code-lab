import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    w = [0] + [int(x) for x in data[1:1 + n]]
    adj = [[] for _ in range(n + 1)]
    idx = 1 + n
    for _ in range(n - 1):
        u, v = int(data[idx]), int(data[idx + 1])
        idx += 2
        adj[u].append(v)
        adj[v].append(u)
    parent = [0] * (n + 1)
    order = [1]
    parent[1] = -1
    for v in order:
        for u in adj[v]:
            if u != parent[v]:
                parent[u] = v
                order.append(u)
    dval = [0] * (n + 1)  # v 에서 아래로 내려가는 가장 좋은 사슬의 합
    dcnt = [0] * (n + 1)  # 그런 사슬의 수
    best, ways = None, 0
    for v in reversed(order):
        kids = [(dval[u], dcnt[u]) for u in adj[v] if u != parent[v]]
        # 아래로 이어 붙일 사슬: 없음(0) 또는 자식 하나
        ext = 0
        for val, _ in kids:
            if val > ext:
                ext = val
        c = 1 if ext == 0 else 0
        for val, cnt in kids:
            if val == ext:
                c += cnt
        dval[v] = w[v] + ext
        dcnt[v] = c
        # v 를 꼭대기로 하는 경로: 자식 사슬을 0개, 1개, 2개 고르기
        d1 = d2 = None
        for val, _ in kids:
            if d1 is None or val > d1:
                d1, d2 = val, d1
            elif d2 is None or val > d2:
                d2 = val
        t = 0
        if d1 is not None and d1 > t:
            t = d1
        if d2 is not None and d1 + d2 > t:
            t = d1 + d2
        total = 1 if t == 0 else 0
        for val, cnt in kids:
            if val == t:
                total += cnt
        if d2 is not None and d1 + d2 == t:
            if d1 > d2:
                a = sum(cnt for val, cnt in kids if val == d1)
                b = sum(cnt for val, cnt in kids if val == d2)
                total += a * b
            else:
                s = sq = 0
                for val, cnt in kids:
                    if val == d1:
                        s += cnt
                        sq += cnt * cnt
                total += (s * s - sq) // 2
        value = w[v] + t
        if best is None or value > best:
            best, ways = value, total
        elif value == best:
            ways += total
    print(best)
    print(ways)


main()
