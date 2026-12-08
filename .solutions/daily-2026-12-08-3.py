import sys
from math import gcd

def main():
    n, a, b = map(int, sys.stdin.read().split())
    l = a // gcd(a, b) * b
    ca, cb, cl = n // a, n // b, n // l
    clap = ca - cl
    stomp = cb - cl
    shout = cl
    say = n - ca - cb + cl

    def msum(k):
        m = n // k
        return k * (m * (m + 1) // 2)

    total = n * (n + 1) // 2 - msum(a) - msum(b) + msum(l)
    print(clap, stomp, shout, say)
    print(total)

main()
