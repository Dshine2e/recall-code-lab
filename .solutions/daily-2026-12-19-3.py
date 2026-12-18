import sys


def main():
    data = sys.stdin.read().split()
    t = int(data[0])
    out = []
    primes = 0
    for i in range(t):
        n = int(data[1 + i])
        pairs = 0
        best = (1, n)
        d = 1
        while d * d <= n:
            if n % d == 0:
                pairs += 1
                best = (d, n // d)
            d += 1
        out.append(f"{pairs} {best[0]} {best[1]}")
        if n > 1 and pairs == 1:
            primes += 1
    out.append(str(primes))
    print("\n".join(out))


main()
