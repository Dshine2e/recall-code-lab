import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    score = [0] + [int(x) for x in data[2:2 + n]]
    adj = [[] for _ in range(n + 1)]
    pos = 2 + n
    for _ in range(m):
        a, b = int(data[pos]), int(data[pos + 1])
        pos += 2
        adj[a].append(b)
        adj[b].append(a)
    seen = [False] * (n + 1)
    groups = 0
    best = None  # (sum, size, smallest)
    for s in range(1, n + 1):
        if seen[s]:
            continue
        groups += 1
        seen[s] = True
        todo = [s]
        total, size = 0, 0
        while todo:
            v = todo.pop()
            total += score[v]
            size += 1
            for w in adj[v]:
                if not seen[w]:
                    seen[w] = True
                    todo.append(w)
        # s 는 이 요소에서 가장 작은 번호(번호 순으로 시작하므로)
        if best is None:
            best = (total, size, s)
        else:
            bt, bs, _ = best
            lhs, rhs = total * bs, bt * size
            if lhs > rhs or (lhs == rhs and size > bs):
                best = (total, size, s)
    print(groups)
    print(best[2], best[1], best[0])


main()
