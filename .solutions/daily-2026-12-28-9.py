import sys

def main():
    data = sys.stdin.buffer.read().split()
    n, q = int(data[0]), int(data[1])
    nxt = list(range(n + 2))  # nxt[x]: x 이후(자신 포함) 첫 빈 사물함 후보, n+1 은 끝

    def find(x):
        root = x
        while nxt[root] != root:
            root = nxt[root]
        while nxt[x] != root:
            nxt[x], x = root, nxt[x]
        return root

    out = []
    walk = 0
    pos = 2
    for _ in range(q):
        t = data[pos]
        if t == b"1":
            p = int(data[pos + 1])
            pos += 2
            x = find(p)
            if x == n + 1:
                x = find(1)
            if x == n + 1:
                out.append("-1")
                continue
            nxt[x] = x + 1
            walk += (x - p) % n
            out.append(str(x))
        else:
            l, r = int(data[pos + 1]), int(data[pos + 2])
            pos += 3
            c = 0
            x = find(l)
            while x <= r:
                nxt[x] = x + 1
                c += 1
                x = find(x + 1)
            out.append(str(c))
    out.append(str(walk))
    sys.stdout.write("\n".join(out) + "\n")

main()
