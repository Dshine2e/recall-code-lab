import sys

def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    adj = [[] for _ in range(n + 1)]
    for i in range(m):
        u, v = int(data[2 + 2 * i]), int(data[3 + 2 * i])
        adj[u].append(v)
        adj[v].append(u)
    color = [-1] * (n + 1)
    bad = 0
    total = 0
    for s in range(1, n + 1):
        if color[s] >= 0:
            continue
        color[s] = 0
        cnt = [1, 0]
        ok = True
        stack = [s]
        while stack:
            v = stack.pop()
            cv = color[v]
            for u in adj[v]:
                if color[u] < 0:
                    color[u] = cv ^ 1
                    cnt[cv ^ 1] += 1
                    stack.append(u)
                elif color[u] == cv:
                    ok = False
        if ok:
            total += min(cnt)
        else:
            bad += 1
    if bad:
        print("NO", bad)
    else:
        print("YES", total)

main()
