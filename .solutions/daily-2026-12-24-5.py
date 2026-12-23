import sys
def main():
    data = sys.stdin.buffer.read().split()
    pos = 0
    n = int(data[0]); m = int(data[1]); pos = 2
    S = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        row = S[i]
        up = S[i - 1]
        acc = 0
        for j in range(1, m + 1):
            acc += int(data[pos]); pos += 1
            row[j] = up[j] + acc
    q = int(data[pos]); pos += 1
    out = []
    for _ in range(q):
        r1 = int(data[pos]); c1 = int(data[pos + 1]); r2 = int(data[pos + 2]); c2 = int(data[pos + 3])
        pos += 4
        total = S[r2][c2] - S[r1 - 1][c2] - S[r2][c1 - 1] + S[r1 - 1][c1 - 1]
        if r2 - r1 >= 2 and c2 - c1 >= 2:
            a, b, c, d = r1 + 1, c1 + 1, r2 - 1, c2 - 1
            total -= S[c][d] - S[a - 1][d] - S[c][b - 1] + S[a - 1][b - 1]
        out.append(total)
    sys.stdout.write('\n'.join(map(str, out)) + '\n')
main()
