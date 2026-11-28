import sys

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

tok = sys.stdin.read().split()
n = int(tok[0])
num, den = 0, 1
for s in tok[1:1 + n]:
    a, b = map(int, s.split("/"))
    num = num * b + a * den
    den = den * b
    g = gcd(abs(num), den)
    num //= g
    den //= g
print(num if den == 1 else f"{num}/{den}")
