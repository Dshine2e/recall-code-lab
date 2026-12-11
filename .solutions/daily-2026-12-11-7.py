import sys


def main():
    data = sys.stdin.read().split()
    n, m = int(data[0]), int(data[1])
    bad = [[False] * (n + 1) for _ in range(n + 1)]
    for i in range(m):
        a, b = int(data[2 + 2 * i]), int(data[3 + 2 * i])
        bad[a][b] = bad[b][a] = True
    seat = [1]
    used = [False] * (n + 1)
    used[1] = True
    count = 0
    first = None

    def go():
        nonlocal count, first
        if len(seat) == n:
            if not bad[seat[-1]][1]:
                count += 1
                if first is None:
                    first = seat[:]
            return
        last = seat[-1]
        row = bad[last]
        for p in range(2, n + 1):
            if not used[p] and not row[p]:
                used[p] = True
                seat.append(p)
                go()
                seat.pop()
                used[p] = False

    go()
    print(count)
    if count:
        print(" ".join(map(str, first)))


main()
