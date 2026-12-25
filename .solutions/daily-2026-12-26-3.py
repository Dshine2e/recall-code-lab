import sys

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

data = sys.stdin.read().split()
n = int(data[0])
p, q = 0, 1
for i in range(n):
    a, b = int(data[1 + 2 * i]), int(data[2 + 2 * i])
    p = p * b + a * q
    q = q * b
    g = gcd(p, q)
    p //= g
    q //= g
print(p if q == 1 else f"{p}/{q}")
w, r = divmod(p, q)
if r == 0:
    print(w)
elif w == 0:
    print(f"{r}/{q}")
else:
    print(f"{w} {r}/{q}")
