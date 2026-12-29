import sys
from collections import deque

MOD = 1_000_000_007
data = sys.stdin.buffer.read().split()
n, m, T, X = int(data[0]), int(data[1]), int(data[2]), int(data[3])
adj = [[] for _ in range(n + 1)]
for i in range(m):
    a = int(data[4 + 3 * i])
    b = int(data[5 + 3 * i])
    c = int(data[6 + 3 * i])
    adj[a].append((b, c))

# 목표에서 닿는 물건만 고르기
reach = [False] * (n + 1)
reach[T] = True
st = [T]
while st:
    v = st.pop()
    for w, _ in adj[v]:
        if not reach[w]:
            reach[w] = True
            st.append(w)

indeg = [0] * (n + 1)
cnt_reach = 0
for v in range(1, n + 1):
    if reach[v]:
        cnt_reach += 1
        for w, _ in adj[v]:
            indeg[w] += 1

need = [0] * (n + 1)
need[T] = X % MOD
# 목표가 고리 안에 있으면 진입 차수가 0 이 되지 않으므로 넣지 않는다
dq = deque([T] if indeg[T] == 0 else [])
done = 0
while dq:
    v = dq.popleft()
    done += 1
    nv = need[v]
    for w, c in adj[v]:
        need[w] = (need[w] + nv * c) % MOD
        indeg[w] -= 1
        if indeg[w] == 0:
            dq.append(w)

if done < cnt_reach:
    print(-1)
else:
    raw = [v for v in range(1, n + 1) if reach[v] and not adj[v]]
    out = [str(len(raw))]
    for v in raw:
        out.append(f"{v} {need[v]}")
    sys.stdout.write("\n".join(out) + "\n")
