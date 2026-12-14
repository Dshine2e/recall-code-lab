import sys


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def main():
    data = sys.stdin.read().split()
    n, t = int(data[0]), int(data[1])
    p = [int(x) for x in data[2:2 + n]]
    l = 1
    for x in p:
        l = l // gcd(l, x) * x
    best = None
    for i in range(n):
        for j in range(i + 1, n):
            v = p[i] // gcd(p[i], p[j]) * p[j]
            if best is None or v < best[0]:
                best = (v, i + 1, j + 1)
    print(l)
    print(t // l)
    print(best[1], best[2], best[0])


main()
