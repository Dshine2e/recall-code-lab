import sys
def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    parent = list(range(n + 1))
    size = [1] * (n + 1)
    edges = [0] * (n + 1)

    def find(x):
        root = x
        while parent[root] != root:
            root = parent[root]
        while parent[x] != root:
            parent[x], x = root, parent[x]
        return root

    k = 0
    for j in range(m):
        x, y = int(data[2 + 2 * j]), int(data[3 + 2 * j])
        rx, ry = find(x), find(y)
        if rx == ry:
            if edges[rx] + 1 > size[rx]:
                break
            edges[rx] += 1
        else:
            if edges[rx] + edges[ry] + 1 > size[rx] + size[ry]:
                break
            if size[rx] < size[ry]:
                rx, ry = ry, rx
            parent[ry] = rx
            size[rx] += size[ry]
            edges[rx] += edges[ry] + 1
        k += 1
    full = 0
    for v in range(1, n + 1):
        if parent[v] == v and edges[v] == size[v]:
            full += size[v]
    print(k)
    print(full)
main()
