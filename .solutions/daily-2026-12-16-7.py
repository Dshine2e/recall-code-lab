import sys

def main():
    data = sys.stdin.read().split()
    n, x = int(data[0]), int(data[1])
    w = sorted((int(v) for v in data[2:2 + n]), reverse=True)
    suffix = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        suffix[i] = suffix[i + 1] + w[i]
    ways = 0
    best = n + 1
    sys.setrecursionlimit(10000)

    def go(i, diff, used):
        nonlocal ways, best
        if abs(diff) > suffix[i]:
            return
        if i == n:
            ways += 1
            if used < best:
                best = used
            return
        go(i + 1, diff, used)
        go(i + 1, diff + w[i], used + 1)
        go(i + 1, diff - w[i], used + 1)

    go(0, x, 0)
    print(ways, best if ways else -1)

main()
