import sys
from math import gcd

data = sys.stdin.read().split()
n, L = int(data[0]), int(data[1])
a = list(map(int, data[2:2 + n]))
cur = 1
for x in a:
    cur = cur // gcd(cur, x) * x
    if cur > L:
        break
if cur > L:
    print(-1)
    print(0)
else:
    print(cur)
    print(L // cur)
