import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    a = list(map(int, data[1:1 + n]))
    keep = a[0]          # i번 곡에서 끝나고 아직 한 곡도 빼지 않은 가장 큰 합
    drop = None          # i번 곡에서 끝나고 한 곡을 뺀 가장 큰 합 (남은 곡 1곡 이상)
    best = keep
    for x in a[1:]:
        new_drop = keep if drop is None else max(drop + x, keep)
        keep = max(keep + x, x)
        drop = new_drop
        best = max(best, keep, drop)
    print(best)


main()
