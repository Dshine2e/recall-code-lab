import sys


def main():
    data = sys.stdin.read().split()
    n, g = int(data[0]), int(data[1])
    bal = 0
    best = 0
    rejected = 0
    first = -1
    idx = 2
    for day in range(1, n + 1):
        kind, x = data[idx], int(data[idx + 1])
        idx += 2
        if kind == "IN":
            bal += x
        elif bal >= x:
            bal -= x
        else:
            rejected += 1
        best = max(best, bal)
        if first == -1 and bal >= g:
            first = day
    print(bal)
    print(best)
    print(rejected)
    print(first)


main()
