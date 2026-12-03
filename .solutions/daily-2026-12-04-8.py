import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, L = int(data[0]), int(data[1])
    pre = [0] * (n + 1)
    for i in range(n):
        pre[i + 1] = pre[i] + int(data[2 + i])
    best = None
    low = None
    for r in range(L, n + 1):
        cand = pre[r - L]
        if low is None or cand < low:
            low = cand
        s = pre[r] - low
        if best is None or s > best:
            best = s
    print(best)


main()
