import sys
from bisect import bisect_left


def lis_end(a):
    tails = []
    res = [0] * len(a)
    for i, x in enumerate(a):
        p = bisect_left(tails, x)
        if p == len(tails):
            tails.append(x)
        else:
            tails[p] = x
        res[i] = p + 1
    return res


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    a = list(map(int, data[1:1 + n]))
    f = lis_end(a)
    g = lis_end([-x for x in reversed(a)])[::-1]
    L = max(f)
    level_count = [0] * (L + 1)
    some = []
    for i in range(n):
        if f[i] + g[i] - 1 == L:
            some.append(i)
            level_count[f[i]] += 1
    must = [i + 1 for i in some if level_count[f[i]] == 1]
    print(L)
    print(len(some))
    print(len(must), *must)


main()
