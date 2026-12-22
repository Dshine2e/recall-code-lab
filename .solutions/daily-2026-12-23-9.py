import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, q = int(data[0]), int(data[1])
    size = 1
    while size < n:
        size *= 2
    NEG = -(1 << 62)
    # 노드마다 합, 가장 큰 접두 합, 가장 큰 접미 합, 가장 큰 구간 합
    sm = [0] * (2 * size)
    pre = [NEG] * (2 * size)
    suf = [NEG] * (2 * size)
    best = [NEG] * (2 * size)
    for i in range(n):
        v = int(data[2 + i])
        k = size + i
        sm[k] = pre[k] = suf[k] = best[k] = v

    def pull(k):
        l, r = 2 * k, 2 * k + 1
        sl, sr = sm[l], sm[r]
        sm[k] = sl + sr
        a = sl + pre[r]
        pre[k] = pre[l] if pre[l] > a else a
        a = sr + suf[l]
        suf[k] = suf[r] if suf[r] > a else a
        a = suf[l] + pre[r]
        b = best[l] if best[l] > best[r] else best[r]
        best[k] = a if a > b else b

    for k in range(size - 1, 0, -1):
        if pre[2 * k + 1] == NEG:  # 오른쪽이 비어 있음
            sm[k], pre[k], suf[k], best[k] = sm[2 * k], pre[2 * k], suf[2 * k], best[2 * k]
        elif pre[2 * k] == NEG:
            sm[k], pre[k], suf[k], best[k] = 0, NEG, NEG, NEG
        else:
            pull(k)
    out = []
    p = 2 + n
    for _ in range(q):
        t, x, y = data[p], int(data[p + 1]), int(data[p + 2])
        p += 3
        if t == b"1":
            k = size + x - 1
            sm[k] = pre[k] = suf[k] = best[k] = y
            k >>= 1
            while k:
                if pre[2 * k + 1] == NEG:
                    sm[k], pre[k], suf[k], best[k] = sm[2 * k], pre[2 * k], suf[2 * k], best[2 * k]
                else:
                    pull(k)
                k >>= 1
        else:
            lo, hi = x - 1 + size, y - 1 + size + 1
            # 왼쪽 결과 (합, 접두, 접미, 최대), 오른쪽 노드는 모아 두었다가 거꾸로 합친다
            ls = 0
            lp = lb = NEG
            lsuf = NEG
            rights = []
            while lo < hi:
                if lo & 1:
                    # 왼쪽 결과 뒤에 노드 lo 붙이기
                    s2, p2, f2, b2 = sm[lo], pre[lo], suf[lo], best[lo]
                    if lb == NEG:
                        ls, lp, lsuf, lb = s2, p2, f2, b2
                    else:
                        a = ls + p2
                        np_ = lp if lp > a else a
                        a = s2 + lsuf
                        nf = f2 if f2 > a else a
                        a = lsuf + p2
                        nb = lb if lb > b2 else b2
                        nb = a if a > nb else nb
                        ls, lp, lsuf, lb = ls + s2, np_, nf, nb
                    lo += 1
                if hi & 1:
                    hi -= 1
                    rights.append(hi)
                lo >>= 1
                hi >>= 1
            for node in reversed(rights):
                s2, p2, f2, b2 = sm[node], pre[node], suf[node], best[node]
                if lb == NEG:
                    ls, lp, lsuf, lb = s2, p2, f2, b2
                else:
                    a = ls + p2
                    np_ = lp if lp > a else a
                    a = s2 + lsuf
                    nf = f2 if f2 > a else a
                    a = lsuf + p2
                    nb = lb if lb > b2 else b2
                    nb = a if a > nb else nb
                    ls, lp, lsuf, lb = ls + s2, np_, nf, nb
            out.append(lb)
    sys.stdout.write("\n".join(map(str, out)) + ("\n" if out else ""))


main()
