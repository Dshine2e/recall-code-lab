import sys


def main():
    data = sys.stdin.read().split()
    a, b = data[0], data[1]
    n, m = len(a), len(b)
    # prev2 = 행 i-2, prev = 행 i-1, cur = 행 i
    prev2 = None
    prev = list(range(m + 1))
    for i in range(1, n + 1):
        ai = a[i - 1]
        ap = a[i - 2] if i >= 2 else None
        cur = [i] + [0] * m
        for j in range(1, m + 1):
            bj = b[j - 1]
            best = prev[j - 1] + (ai != bj)
            v = prev[j] + 1
            if v < best:
                best = v
            v = cur[j - 1] + 1
            if v < best:
                best = v
            if j >= 2 and i >= 2 and ai != bj and ai == b[j - 2] and ap == bj:
                v = prev2[j - 2] + 1
                if v < best:
                    best = v
            cur[j] = best
        prev2, prev = prev, cur
    print(prev[m])


main()
