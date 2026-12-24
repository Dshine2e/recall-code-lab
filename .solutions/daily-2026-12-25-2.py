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
        if is_prime(n):
            out.append("PRIME")
            continue
        p = n - 1
        while not is_prime(p):
            p -= 1
        r = n + 1
        while not is_prime(r):
            r += 1
        near = p if n - p <= r - n else r
        out.append(f"{p} {r} {near}")
    print("\n".join(out))


main()
