import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, q = int(data[0]), int(data[1])
    parent = list(range(n + 1))
    diff = [0] * (n + 1)  # diff[v] = 무게(v) - 무게(parent[v])
    size = [1] * (n + 1)

    def find(v):
        path = []
        while parent[v] != v:
            path.append(v)
            v = parent[v]
        root = v
        # 루트에 가까운 쪽부터 차이를 누적해 바로 루트를 가리키게 함
        acc = 0
        for u in reversed(path):
            acc += diff[u]
            diff[u] = acc
            parent[u] = root
        return root

    out = []
    pos = 2
    for _ in range(q):
        t = data[pos]
        if t == b"1":
            a, b, w = int(data[pos + 1]), int(data[pos + 2]), int(data[pos + 3])
            pos += 4
            ra, rb = find(a), find(b)
            if ra == rb:
                out.append("OK" if diff[b] - diff[a] == w else "CONFLICT")
                continue
            # 무게(b) - 무게(a) = w 를 대표끼리의 차이로 바꾸기
            # 무게(rb) - 무게(ra) = w + diff[a] - diff[b]
            d = w + diff[a] - diff[b]
            if size[ra] < size[rb]:
                parent[ra] = rb
                diff[ra] = -d
                size[rb] += size[ra]
            else:
                parent[rb] = ra
                diff[rb] = d
                size[ra] += size[rb]
            out.append("OK")
        else:
            a, b = int(data[pos + 1]), int(data[pos + 2])
            pos += 3
            if find(a) != find(b):
                out.append("UNKNOWN")
            else:
                out.append(str(diff[b] - diff[a]))
    sys.stdout.write("\n".join(out) + "\n")


main()
