import sys
from math import gcd

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    out = []
    for i in range(n):
        a, b = int(data[1 + 2 * i]), int(data[2 + 2 * i])
        l = a // gcd(a, b) * b
        out.append(f"{l} {l // a} {l // b}")
    print("\n".join(out))

main()
