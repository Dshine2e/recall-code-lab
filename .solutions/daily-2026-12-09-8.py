import sys

def main():
    data = sys.stdin.buffer.read().split()
    n, q = int(data[0]), int(data[1])
    adj = [[] for _ in range(n + 1)]
    idx = 2
    for _ in range(n - 1):
        a, b = int(data[idx]), int(data[idx + 1])
        idx += 2
        adj[a].append(b)
        adj[b].append(a)
    tin = [0] * (n + 1)
    tout = [0] * (n + 1)
    visited = [False] * (n + 1)
    timer = 0
    stack = [(1, 0)]
    visited[1] = True
    while stack:
        v, state = stack.pop()
        if state == 1:
            timer += 1
            tout[v] = timer
            continue
        timer += 1
        tin[v] = timer
        stack.append((v, 1))
        for w in adj[v]:
            if not visited[w]:
                visited[w] = True
                stack.append((w, 0))
    out = []
    for _ in range(q):
        u, v = int(data[idx]), int(data[idx + 1])
        idx += 2
        if tin[u] < tin[v] and tout[v] < tout[u]:
            out.append("BOSS")
        elif tin[v] < tin[u] and tout[u] < tout[v]:
            out.append("SUB")
        else:
            out.append("NONE")
    sys.stdout.write("\n".join(out) + "\n")

main()
