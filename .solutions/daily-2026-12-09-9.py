import sys

def main():
    data = sys.stdin.buffer.read().split()
    n, k = int(data[0]), int(data[1])
    a = sorted(int(x) for x in data[2:2 + n])

    def count_le(x):
        # 합이 x 이하인 짝(i < j) 수: 오른쪽 끝을 왼쪽으로 줄여 가며 센다
        total = 0
        j = n - 1
        for i in range(n):
            while j > i and a[i] + a[j] > x:
                j -= 1
            if j <= i:
                break
            total += j - i
        return total

    lo, hi = a[0] + a[1], a[-1] + a[-2]
    while lo < hi:
        mid = (lo + hi) // 2
        if count_le(mid) >= k:
            hi = mid
        else:
            lo = mid + 1
    same = count_le(lo) - count_le(lo - 1)
    print(lo)
    print(same)

main()
