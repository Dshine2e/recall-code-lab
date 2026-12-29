import sys

data = sys.stdin.buffer.read().split()
n, D = int(data[0]), int(data[1])
adj = [[] for _ in range(n + 1)]
for i in range(n - 1):
    a = int(data[2 + 2 * i])
    b = int(data[3 + 2 * i])
    adj[a].append(b)
    adj[b].append(a)
parent = [0] * (n + 1)
order = []
seen = [False] * (n + 1)
seen[1] = True
stack = [1]
while stack:
    v = stack.pop()
    order.append(v)
    for w in adj[v]:
        if not seen[w]:
            seen[w] = True
            parent[w] = v
            stack.append(w)
height = [0] * (n + 1)
hi = [-1] * (n + 1)
lo = [10**9] * (n + 1)
kids = [0] * (n + 1)
for v in reversed(order):
    if kids[v] > 0:
        height[v] = hi[v] + 1
    p = parent[v]
    if p:
        h = height[v]
        kids[p] += 1
        if h > hi[p]:
            hi[p] = h
        if h < lo[p]:
            lo[p] = h
cnt = 0
best = -1
best_v = -1
for v in range(1, n + 1):
    if kids[v] >= 2:
        d = hi[v] - lo[v]
        if d >= D:
            cnt += 1
        if d > best:
            best = d
            best_v = v
print(cnt)
print(f"{best_v} {best}" if best_v != -1 else "-1")
