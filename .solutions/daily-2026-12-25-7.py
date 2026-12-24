import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, k, t = int(data[0]), int(data[1]), int(data[2])
    a = list(map(int, data[3:3 + n]))
    cur = sum(a[:k])               # 1번 자리에서 시작하는 창
    best = cur
    best_start = 1
    good = 1 if cur >= t else 0
    for s in range(1, n):          # 0-based 시작 s: a[s-1] 이 나가고 a[(s+k-1) % n] 이 들어옴
        cur += a[(s + k - 1) % n] - a[s - 1]
        if cur > best:
            best = cur
            best_start = s + 1
        if cur >= t:
            good += 1
    print(best, best_start)
    print(good)


main()
