import sys
from bisect import bisect_left

def build(arr):
    # by[k] = 이 절반에서 k개를 A 팀에 넣었을 때 (A 합 - B 합) 목록
    by = [[0]]
    for a in arr:
        nb = [[] for _ in range(len(by) + 1)]
        for k, lst in enumerate(by):
            nb[k].extend(d - a for d in lst)
            nb[k + 1].extend(d + a for d in lst)
        by = nb
    return by

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    a = list(map(int, data[1:1 + n]))
    h = n // 2
    left, right = build(a[:h]), build(a[h:])
    for lst in right:
        lst.sort()
    best = None
    for k, lst in enumerate(left):
        need = h - k
        if need < 0 or need >= len(right):
            continue
        r = right[need]
        m = len(r)
        for d in lst:
            i = bisect_left(r, -d)
            if i < m:
                v = d + r[i]
                if best is None or v < best:
                    best = v
            if i > 0:
                v = -(d + r[i - 1])
                if best is None or v < best:
                    best = v
    print(best)

main()
