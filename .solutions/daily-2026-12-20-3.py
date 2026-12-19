import sys

data = sys.stdin.read().split()
n, m = int(data[0]), int(data[1])
a = [int(x) for x in data[2:2 + n]]


def gcd(x, y):
    while y:
        x, y = y, x % y
    return x


g = 0
for x in a:
    g = gcd(g, x)
small = [x // g for x in a]
total = sum(small)
k = (m + total - 1) // total
if k < 1:
    k = 1
print(g)
print(" ".join(map(str, small)))
print(k)
