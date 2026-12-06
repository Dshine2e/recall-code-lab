import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, f = int(data[0]), int(data[1])
    prices = data[2:2 + n]
    NEG = -(1 << 62)
    free, hold, rest = 0, NEG, NEG  # 빈 창고(살 수 있음), 트럭 보관 중, 오늘 판 날
    for x in prices:
        p = int(x)
        nhold = max(hold, free - p)
        nrest = hold + p - f if hold > NEG else NEG
        nfree = max(free, rest)
        free, hold, rest = nfree, nhold, nrest
    print(max(free, rest))


main()
