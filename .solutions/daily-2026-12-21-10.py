import sys

MOD = 1_000_000_007


def main():
    data = sys.stdin.read().split()
    r, c, k = int(data[0]), int(data[1]), int(data[2])
    g = data[3:3 + r]
    NEG = -1
    # cnt[j][m] : 이 행 j열까지 오는 경로 중 합 % k == m 인 경로 수, best[j][m] : 그때 가장 큰 합
    prev_cnt = [None] * c
    prev_best = [None] * c
    for i in range(r):
        cur_cnt = [None] * c
        cur_best = [None] * c
        for j in range(c):
            ch = g[i][j]
            if ch == "#":
                continue
            v = int(ch)
            cnt = [0] * k
            best = [NEG] * k
            if i == 0 and j == 0:
                cnt[0] = 1
                best[0] = 0
            for sc, sb in ((prev_cnt[j], prev_best[j]), (cur_cnt[j - 1] if j else None, cur_best[j - 1] if j else None)):
                if sc is None:
                    continue
                for m in range(k):
                    if sc[m]:
                        cnt[m] = (cnt[m] + sc[m]) % MOD
                    if sb[m] > best[m]:
                        best[m] = sb[m]
            s = v % k
            if s:
                cnt = cnt[-s:] + cnt[:-s]
                best = best[-s:] + best[:-s]
            best = [b + v if b >= 0 else NEG for b in best]
            cur_cnt[j] = cnt
            cur_best[j] = best
        prev_cnt, prev_best = cur_cnt, cur_best
    end_c, end_b = prev_cnt[c - 1], prev_best[c - 1]
    if end_c is None:
        print(0)
        print(-1)
    else:
        print(end_c[0])
        print(end_b[0])


main()
