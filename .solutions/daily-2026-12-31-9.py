import sys

MOD = 1_000_000_007


def main():
    a, b, c = sys.stdin.read().split()
    n, m = len(a), len(b)
    if n + m != len(c):
        print(0)
        print(-1)
        return
    # cnt[i][j], ok[i][j]: c[i+j:] 를 a[i:] 와 b[j:] 를 끼워 넣어 만드는 방법 수와 가능 여부
    cnt = [[0] * (m + 1) for _ in range(n + 1)]
    ok = [[False] * (m + 1) for _ in range(n + 1)]
    cnt[n][m] = 1
    ok[n][m] = True
    for i in range(n, -1, -1):
        ci, oi = cnt[i], ok[i]
        cn = cnt[i + 1] if i < n else None
        on = ok[i + 1] if i < n else None
        ai = a[i] if i < n else ""
        for j in range(m, -1, -1):
            if i == n and j == m:
                continue
            ch = c[i + j]
            v = 0
            f = False
            if i < n and ai == ch and on[j]:
                v = cn[j]
                f = True
            if j < m and b[j] == ch and oi[j + 1]:
                v += ci[j + 1]
                f = True
            ci[j] = v % MOD
            oi[j] = f
    if not ok[0][0]:
        print(0)
        print(-1)
        return
    out = []
    i = j = 0
    while i + j < n + m:
        if i < n and a[i] == c[i + j] and ok[i + 1][j]:
            out.append("A")
            i += 1
        else:
            out.append("B")
            j += 1
    print(cnt[0][0])
    print("".join(out))


main()
