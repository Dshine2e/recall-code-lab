import sys

def main():
    data = list(map(int, sys.stdin.read().split()))
    n = data[0]
    a = data[1:1 + n]
    hi = lo = a[0]
    highs, lows = [], []
    for day in range(2, n + 1):
        x = a[day - 1]
        if x > hi:
            hi = x
            highs.append(day)
        if x < lo:
            lo = x
            lows.append(day)
    print(" ".join(map(str, [len(highs)] + highs)))
    print(" ".join(map(str, [len(lows)] + lows)))

main()
