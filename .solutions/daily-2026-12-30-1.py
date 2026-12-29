import sys


def main():
    data = sys.stdin.read().split()
    n, c = int(data[0]), int(data[1])
    level = 0
    wasted = 0
    short_days = 0
    short_total = 0
    pos = 2
    for _ in range(n):
        a, b = int(data[pos]), int(data[pos + 1])
        pos += 2
        level += a
        if level > c:
            wasted += level - c
            level = c
        if level >= b:
            level -= b
        else:
            short_days += 1
            short_total += b - level
            level = 0
    print(level)
    print(wasted)
    print(short_days, short_total)


main()
