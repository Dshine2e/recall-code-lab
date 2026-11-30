import sys
def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    adj = [[] for _ in range(n + 1)]
    p = 1
    for _ in range(n - 1):
        a = int(data[p]); b = int(data[p + 1]); w = int(data[p + 2]); p += 3
        adj[a].append((b, w)); adj[b].append((a, w))
    INF = 1 << 60
    par = [0] * (n + 1)
    pw = [INF] * (n + 1)
    dep = [0] * (n + 1)
    order = [1]
    seen = [False] * (n + 1)
    seen[1] = True
    for v in order:
        for w, c in adj[v]:
            if not seen[w]:
                seen[w] = True
                par[w] = v; pw[w] = c; dep[w] = dep[v] + 1
                order.append(w)
    LOG = max(1, n.bit_length())
    up = [par]
    mn = [pw]
    for k in range(1, LOG):
        pu, pm = up[-1], mn[-1]
        nu = [pu[pu[v]] for v in range(n + 1)]
        nm = [pm[v] if pm[v] < pm[pu[v]] else pm[pu[v]] for v in range(n + 1)]
        up.append(nu); mn.append(nm)
    q = int(data[p]); p += 1
    out = []
    for _ in range(q):
        u = int(data[p]); v = int(data[p + 1]); p += 2
        best = INF
        du, dv = dep[u], dep[v]
        if du < dv:
            u, v, du, dv = v, u, dv, du
        diff = du - dv
        k = 0
        while diff:
            if diff & 1:
                if mn[k][u] < best:
                    best = mn[k][u]
                u = up[k][u]
            diff >>= 1; k += 1
        if u != v:
            for k in range(LOG - 1, -1, -1):
                uk = up[k]
                if uk[u] != uk[v]:
                    m = mn[k]
                    if m[u] < best: best = m[u]
                    if m[v] < best: best = m[v]
                    u = uk[u]; v = uk[v]
            if pw[u] < best: best = pw[u]
            if pw[v] < best: best = pw[v]
            u = par[u]
        out.append(f"{best} {du + dv - 2 * dep[u]}")
    sys.stdout.write("\n".join(out) + "\n")
main()
