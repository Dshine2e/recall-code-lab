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
    data = sys.stdin.read().split()
    q = int(data[0])
    out = []
    for i in range(1, q + 1):
        n = int(data[i])
        cnt = 0
        best = None
        for p in range(2, n // 2 + 1):
            if is_prime(p) and is_prime(n - p):
                cnt += 1
                best = (p, n - p)
        out.append(f"{cnt} {best[0]} {best[1]}")
    print("\n".join(out))


main()
