import sys


def dark_length(ps, road, r):
    covered = 0
    end = 0  # 지금까지 밝힌 부분의 오른쪽 끝(0 부터)
    for p in ps:
        lo = p - r
        hi = p + r
        if lo < end:
            lo = end
        if hi > road:
            hi = road
        if hi > lo:
            covered += hi - lo
            end = hi
    return road - covered


def main():
    data = sys.stdin.buffer.read().split()
    n, road, d = int(data[0]), int(data[1]), int(data[2])
    ps = sorted(int(x) for x in data[3:3 + n])
    lo, hi = 0, road  # 반지름 road 면 길 전체가 밝다
    while lo < hi:
        mid = (lo + hi) // 2
        if dark_length(ps, road, mid) <= d:
            hi = mid
        else:
            lo = mid + 1
    print(lo, dark_length(ps, road, lo))


main()
