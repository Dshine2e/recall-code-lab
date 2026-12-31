import sys


def is_prime(x):
    if x < 2:
        return False
    d = 2
    while d * d <= x:
        if x % d == 0:
            return False
        d += 1
    return True


def main():
    a, b = map(int, sys.stdin.read().split())
    count = 0
    prev = -1
    best = -1
    best_pair = None
    twins = 0
    for x in range(a, b + 1):
        if not is_prime(x):
            continue
        count += 1
        if prev != -1:
            gap = x - prev
            if gap > best:
                best = gap
                best_pair = (prev, x)
            if gap == 2:
                twins += 1
        prev = x
    print(count)
    if best_pair is None:
        print(-1)
    else:
        print(best, best_pair[0], best_pair[1])
    print(twins)


main()
