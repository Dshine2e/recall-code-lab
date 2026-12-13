import sys

def main():
    data = sys.stdin.read().split()
    t = int(data[0])
    out = []
    for k in range(1, t + 1):
        x = int(data[k])
        n = x
        parts = []
        cnt = 1
        p = 2
        while p * p <= n:
            if n % p == 0:
                e = 0
                while n % p == 0:
                    n //= p
                    e += 1
                parts.append(f"{p}^{e}" if e > 1 else str(p))
                cnt *= e + 1
            p += 1
        if n > 1:
            parts.append(str(n))
            cnt *= 2
        out.append(f"{x} = " + " * ".join(parts))
        out.append(str(cnt))
    print("\n".join(out))

main()
