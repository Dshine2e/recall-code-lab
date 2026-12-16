import sys
from collections import deque

def main():
    data = sys.stdin.buffer.read().split()
    r, c = int(data[0]), int(data[1])
    g = b"".join(data[2:2 + r])
    total = r * c
    pair = [-1] * total
    seen = {}
    s = e = -1
    for i in range(total):
        ch = g[i]
        if ch == 83:
            s = i
        elif ch == 69:
            e = i
        elif 97 <= ch <= 122:
            if ch in seen:
                j = seen[ch]
                pair[i], pair[j] = j, i
            else:
                seen[ch] = i
    dist = [-1] * total
    dist[s] = 0
    q = deque([s])
    while q:
        v = q.popleft()
        if v == e:
            break
        d = dist[v] + 1
        y, x = divmod(v, c)
        nb = []
        if y > 0: nb.append(v - c)
        if y < r - 1: nb.append(v + c)
        if x > 0: nb.append(v - 1)
        if x < c - 1: nb.append(v + 1)
        if pair[v] >= 0: nb.append(pair[v])
        for w in nb:
            if dist[w] < 0 and g[w] != 35:
                dist[w] = d
                q.append(w)
    print(dist[e])

main()
