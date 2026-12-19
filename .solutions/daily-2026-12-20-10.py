import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, k = int(data[0]), int(data[1])
    a = list(map(int, data[2:2 + n]))

    def parts(x):
        # 앞에서부터 차이가 x 이하인 동안 최대한 길게 싣기
        cnt = 1
        lo = hi = a[0]
        for v in a:
            if v < lo:
                if hi - v > x:
                    cnt += 1
                    lo = hi = v
                else:
                    lo = v
            elif v > hi:
                if v - lo > x:
                    cnt += 1
                    lo = hi = v
                else:
                    hi = v
        return cnt

    left, right = 0, max(a) - min(a)
    while left < right:
        mid = (left + right) // 2
        if parts(mid) <= k:
            right = mid
        else:
            left = mid + 1
    print(left, parts(left))


main()
