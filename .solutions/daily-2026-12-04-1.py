import sys

data = sys.stdin.read().split()
n, k = int(data[0]), int(data[1])
a = [0] * (n + 1)
for i in range(1, n):
    a[i] = int(data[1 + i])
rolls = list(map(int, data[1 + n:1 + n + k]))

pos = 0
used = 0
follow = 0
for d in rolls:
    used += 1
    pos += d
    if pos > n:
        pos = 2 * n - pos
    if 1 <= pos <= n - 1 and a[pos] != 0:
        pos += a[pos]
        follow += 1
    if pos == n:
        break
print(pos, used, follow)
