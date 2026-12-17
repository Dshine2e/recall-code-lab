import sys
from collections import deque


def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    rev = [[] for _ in range(n + 1)]
    deg = [0] * (n + 1)
    idx = 2
    for _ in range(m):
        u, v = int(data[idx]), int(data[idx + 1])
        idx += 2
        rev[v].append(u)
        deg[u] += 1
    # 0: 미정(비김), 1: 이김, 2: 짐
    state = [0] * (n + 1)
    dq = deque()
    for v in range(1, n + 1):
        if deg[v] == 0:
            state[v] = 2
            dq.append(v)
    while dq:
        v = dq.popleft()
        for u in rev[v]:
            if state[u]:
                continue
            if state[v] == 2:
                state[u] = 1
                dq.append(u)
            else:
                deg[u] -= 1
                if deg[u] == 0:
                    state[u] = 2
                    dq.append(u)
    ch = "DWL"
    s = "".join(ch[state[v]] for v in range(1, n + 1))
    print(s)
    print(s.count("W"), s.count("L"), s.count("D"))


main()
