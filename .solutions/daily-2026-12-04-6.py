import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, m, a, b = int(data[0]), int(data[1]), int(data[2]), int(data[3])
    P = [[0] * (m + 1) for _ in range(n + 1)]
    p = 4
    for i in range(1, n + 1):
        row = P[i]
        prev = P[i - 1]
        run = 0
        for j in range(1, m + 1):
            run += int(data[p])
            p += 1
            row[j] = prev[j] + run
    best = None
    cnt = 0
    shapes = [(a, b)] if a == b else [(a, b), (b, a)]
    for h, w in shapes:
        if h > n or w > m:
            continue
        for i in range(h, n + 1):
            r1 = P[i]
            r0 = P[i - h]
            for j in range(w, m + 1):
                s = r1[j] - r0[j] - r1[j - w] + r0[j - w]
                if best is None or s > best:
                    best, cnt = s, 1
                elif s == best:
                    cnt += 1
    print(best, cnt)


main()
