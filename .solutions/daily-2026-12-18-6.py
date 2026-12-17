import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, m, d = int(data[0]), int(data[1]), int(data[2])
    idx = 3
    a = []
    for _ in range(n):
        a.append((int(data[idx]), int(data[idx + 1])))
        idx += 2
    b = []
    for _ in range(m):
        b.append((int(data[idx]), int(data[idx + 1])))
        idx += 2
    i = j = 0
    total = 0
    cnt = 0
    first = -1
    while i < n and j < m:
        lo = max(a[i][0], b[j][0])
        hi = min(a[i][1], b[j][1])
        if lo < hi:
            total += hi - lo
            if hi - lo >= d:
                cnt += 1
                if first == -1:
                    first = lo
        if a[i][1] < b[j][1]:
            i += 1
        else:
            j += 1
    print(total)
    print(cnt)
    print(first)


main()
