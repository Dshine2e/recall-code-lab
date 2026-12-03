import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    s = [[int(data[1 + i * n + j]) for j in range(n)] for i in range(n)]
    full = 1 << n
    best = [-1] * full
    ways = [0] * full
    best[0] = 0
    ways[0] = 1
    pc = [0] * full
    for mask in range(1, full):
        pc[mask] = pc[mask >> 1] + (mask & 1)
    for mask in range(full - 1):
        b = best[mask]
        if b < 0:
            continue
        w = ways[mask]
        row = s[pc[mask]]
        for j in range(n):
            if mask >> j & 1 or row[j] < 0:
                continue
            nm = mask | (1 << j)
            v = b + row[j]
            if v > best[nm]:
                best[nm] = v
                ways[nm] = w
            elif v == best[nm]:
                ways[nm] += w
    if best[full - 1] < 0:
        print(-1)
    else:
        print(best[full - 1], ways[full - 1])


main()
