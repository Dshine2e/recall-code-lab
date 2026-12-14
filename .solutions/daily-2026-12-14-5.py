import sys


def main():
    data = sys.stdin.buffer.read().split()
    pos = 0
    n, m = int(data[0]), int(data[1])
    pos = 2
    pre = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        row = pre[i]
        up = pre[i - 1]
        run = 0
        for j in range(1, m + 1):
            run += int(data[pos])
            pos += 1
            row[j] = up[j] + run
    q = int(data[pos])
    pos += 1

    def rect(r1, r2, c1, c2):
        return pre[r2][c2] - pre[r1 - 1][c2] - pre[r2][c1 - 1] + pre[r1 - 1][c1 - 1]

    out = []
    for _ in range(q):
        r1, r2, c1, c2 = (int(x) for x in data[pos:pos + 4])
        pos += 4
        if c1 <= c2:
            out.append(rect(r1, r2, c1, c2))
        else:
            out.append(rect(r1, r2, c1, m) + rect(r1, r2, 1, c2))
    sys.stdout.write("\n".join(map(str, out)) + "\n")


main()
