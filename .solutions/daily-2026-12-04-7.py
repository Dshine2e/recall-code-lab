import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, m, k = int(data[0]), int(data[1]), int(data[2])
    a = [int(x) for x in data[3:3 + n]]
    p = 3 + n
    ops = []
    for _ in range(m):
        ops.append((int(data[p]), int(data[p + 1]), int(data[p + 2])))
        p += 3
    times = [0] * (m + 2)
    for _ in range(k):
        x, y = int(data[p]), int(data[p + 1])
        p += 2
        times[x] += 1
        times[y + 1] -= 1
    diff = [0] * (n + 2)
    run = 0
    for j in range(1, m + 1):
        run += times[j]
        if run:
            l, r, v = ops[j - 1]
            diff[l] += v * run
            diff[r + 1] -= v * run
    out = []
    add = 0
    for i in range(1, n + 1):
        add += diff[i]
        out.append(a[i - 1] + add)
    print(" ".join(map(str, out)))


main()
