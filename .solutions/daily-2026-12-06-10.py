import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, m, k = int(data[0]), int(data[1]), int(data[2])
    parent = list(range(n + 1))

    def find(x):
        root = x
        while parent[root] != root:
            root = parent[root]
        while parent[x] != root:
            parent[x], x = root, parent[x]
        return root

    comps = n
    cand = []
    pos = 3
    for _ in range(m):
        u, v, c = int(data[pos]), int(data[pos + 1]), int(data[pos + 2])
        pos += 3
        if c == 0:
            ru, rv = find(u), find(v)
            if ru != rv:
                parent[ru] = rv
                comps -= 1
        else:
            cand.append((c, u, v))
    if comps < k:
        print(-1)
        return
    cand.sort()
    total = 0
    for c, u, v in cand:
        if comps == k:
            break
        ru, rv = find(u), find(v)
        if ru != rv:
            parent[ru] = rv
            comps -= 1
            total += c
    print(total if comps == k else -1)


main()
