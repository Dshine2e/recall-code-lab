import sys

def main():
    data = sys.stdin.buffer.read().split()
    n, m, q = int(data[0]), int(data[1]), int(data[2])
    kinds = "BCP"
    pre = [[[0] * (m + 1) for _ in range(n + 1)] for _ in range(3)]
    for i in range(1, n + 1):
        row = data[2 + i].decode()
        for t in range(3):
            ch = kinds[t]
            cur, above = pre[t][i], pre[t][i - 1]
            run = 0
            for j in range(1, m + 1):
                if row[j - 1] == ch:
                    run += 1
                cur[j] = above[j] + run
    out = []
    idx = 3 + n
    for _ in range(q):
        r1, c1, r2, c2 = (int(x) for x in data[idx:idx + 4])
        idx += 4
        cnt = []
        for t in range(3):
            p = pre[t]
            cnt.append(p[r2][c2] - p[r1 - 1][c2] - p[r2][c1 - 1] + p[r1 - 1][c1 - 1])
        best = max(cnt)
        out.append("".join(kinds[t] for t in range(3) if cnt[t] == best) + " " + str(best))
    sys.stdout.write("\n".join(out) + "\n")

main()
