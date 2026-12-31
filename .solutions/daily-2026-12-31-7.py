import sys


def main():
    data = sys.stdin.read().split()
    n, m, k = int(data[0]), int(data[1]), int(data[2])
    fixed = [0] + [int(x) for x in data[3:3 + n]]
    adj = [[] for _ in range(n + 1)]
    pos = 3 + n
    for _ in range(m):
        a, b = int(data[pos]), int(data[pos + 1])
        pos += 2
        adj[a].append(b)
        adj[b].append(a)
    color = [0] * (n + 1)
    count = 0
    first = None

    def go(v):
        nonlocal count, first
        if v > n:
            count += 1
            if first is None:
                first = color[1:]
            return
        choices = [fixed[v]] if fixed[v] else range(1, k + 1)
        for c in choices:
            ok = True
            for w in adj[v]:
                if w < v and color[w] == c:
                    ok = False
                    break
            if ok:
                color[v] = c
                go(v + 1)
                color[v] = 0

    go(1)
    print(count)
    print(-1 if first is None else " ".join(map(str, first)))


main()
