import sys
from math import gcd
data = list(map(int, sys.stdin.read().split()))
n = data[0]
res = []
for i in range(n):
    x1, y1, x2, y2 = data[1 + 4 * i: 5 + 4 * i]
    dx, dy = x2 - x1, y2 - y1
    g = gcd(abs(dx), abs(dy))
    if g == 0:
        res.append("1 0 0")
    else:
        res.append(f"{g + 1} {dx // g} {dy // g}")
print("\n".join(res))
