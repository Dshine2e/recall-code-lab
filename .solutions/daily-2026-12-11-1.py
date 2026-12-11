import sys


def digit_sum(x):
    s = 0
    while x > 0:
        s += x % 10
        x //= 10
    return s


def main():
    h, m = map(int, sys.stdin.read().split())
    count = 0
    first = last = None
    for hh in range(h):
        for mm in range(m):
            if digit_sum(hh) == digit_sum(mm):
                count += 1
                if first is None:
                    first = (hh, mm)
                last = (hh, mm)
    print(count)
    print("%02d:%02d" % first)
    print("%02d:%02d" % last)


main()
