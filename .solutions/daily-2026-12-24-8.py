import sys
def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    children = [[] for _ in range(n + 1)]
    for i in range(2, n + 1):
        children[int(data[i - 1])].append(i)
    tin = [0] * (n + 1)
    tout = [0] * (n + 1)
    depth = [0] * (n + 1)
    timer = 0
    stack = [1]
    idx = [0] * (n + 1)
    tin[1] = 0
    while stack:
        v = stack[-1]
        if idx[v] < len(children[v]):
            c = children[v][idx[v]]
            idx[v] += 1
            timer += 1
            tin[c] = timer
            depth[c] = depth[v] + 1
            stack.append(c)
        else:
            tout[v] = timer
            stack.pop()
    pos = n
    q = int(data[pos]); pos += 1
    out = []
    for _ in range(q):
        u = int(data[pos]); v = int(data[pos + 1]); pos += 2
        if u == v:
            out.append("SAME")
        elif tin[u] <= tin[v] <= tout[u]:
            out.append(f"BOSS {depth[v] - depth[u]}")
        elif tin[v] <= tin[u] <= tout[v]:
            out.append(f"STAFF {depth[u] - depth[v]}")
        else:
            out.append("NONE")
    sys.stdout.write('\n'.join(out) + '\n')
main()
