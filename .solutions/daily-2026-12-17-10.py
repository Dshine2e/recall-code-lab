import sys
def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    xs = [int(v) for v in data[1:1 + 2 * n:2]]
    ys = [int(v) for v in data[2:2 + 2 * n:2]]
    edges = []
    for c in (xs, ys):
        order = sorted(range(n), key=c.__getitem__)
        for a, b in zip(order, order[1:]):
            edges.append((c[b] - c[a], a, b))
    edges.sort()
    parent = list(range(n))

    def find(x):
        root = x
        while parent[root] != root:
            root = parent[root]
        while parent[x] != root:
            parent[x], x = root, parent[x]
        return root

    total = 0
    biggest = 0
    used = 0
    for w, a, b in edges:
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb
            total += w
            biggest = w
            used += 1
            if used == n - 1:
                break
    print(total)
    print(biggest)
main()
