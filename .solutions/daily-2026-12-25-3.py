import sys


def main():
    a, l, m = map(int, sys.stdin.read().split())
    cnt = [0] * l          # cnt[k] = 나이가 k 인 줄기 수 (0 ≤ k < L)
    cnt[0] = 1
    totals = []
    for _ in range(m):
        new = sum(cnt[a:])
        cnt = [new] + cnt[:l - 1]   # 모두 한 살 먹고, 나이 L 이 된 줄기는 버림
        totals.append(sum(cnt))
    best = max(totals)
    print(" ".join(map(str, totals)))
    print(best, totals.index(best) + 1)


main()
