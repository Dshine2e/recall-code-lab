import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    xs = list(map(int, data[1:1 + 2 * n:2]))
    ys = list(map(int, data[2:2 + 2 * n:2]))
    ux = sorted(set(xs))
    uy = sorted(set(ys))
    rx = {v: i + 1 for i, v in enumerate(ux)}
    ry = {v: i + 1 for i, v in enumerate(uy)}
    cx = [rx[v] for v in xs]
    cy = [ry[v] for v in ys]
    col = [0] * (len(ux) + 1)
    row = [0] * (len(uy) + 1)
    for a in cx:
        col[a] += 1
    for b in cy:
        row[b] += 1
    out = [f"{len(ux)} {len(uy)}"]
    best = 0
    ways = 0
    for a, b in zip(cx, cy):
        out.append(f"{a} {b}")
        v = col[a] + row[b] - 1
        if v > best:
            best, ways = v, 1
        elif v == best:
            ways += 1
    out.append(f"{best} {ways}")
    sys.stdout.write("\n".join(out) + "\n")


main()
