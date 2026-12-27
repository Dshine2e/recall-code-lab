import sys

def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    edges = []
    for i in range(m):
        u, v, w, c = (int(x) for x in data[2 + 4 * i: 6 + 4 * i])
        edges.append((w, c, u, v))
    edges.sort()
    par = list(range(n + 1))
    size = [1] * (n + 1)

    def find(x):
        root = x
        while par[root] != root:
            root = par[root]
        while par[x] != root:
            par[x], x = root, par[x]
        return root

    total = 0
    newc = 0
    used = 0
    for w, c, u, v in edges:
        a, b = find(u), find(v)
        if a == b:
            continue
        if size[a] < size[b]:
            a, b = b, a
        par[b] = a
        size[a] += size[b]
        total += w
        newc += c
        used += 1
        if used == n - 1:
            break
    if used != n - 1:
        print(-1)
    else:
        print(total, newc)

main()
