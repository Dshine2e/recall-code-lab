import sys
from math import gcd, isqrt


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    a = list(map(int, data[1:1 + n]))
    g = 0
    for x in a:
        g = gcd(g, abs(x - a[0]))
    if g == 0:
        print(-1)
        return
    cnt = 0
    small = 0
    for d in range(1, isqrt(g) + 1):
        if g % d == 0:
            cnt += 1 if d * d == g else 2
            if small == 0 and d >= 2:
                small = d
    cnt -= 1  # d = 1 제외
    if cnt == 0:
        print(0)
        return
    if small == 0:
        small = g  # g 가 소수
    print(cnt)
    print(small, g)


main()
