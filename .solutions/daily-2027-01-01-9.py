import sys

data = sys.stdin.read().split()
n = int(data[0])
h = list(map(int, data[1:1 + n]))
pre = [0] * (n + 1)
for i in range(n):
    pre[i + 1] = pre[i] + h[i]
# f[l][r]: 0-based, l..r inclusive; empty segment = 0
f = [[0] * (n + 1) for _ in range(n + 1)]
for length in range(1, n + 1):
    for l in range(0, n - length + 1):
        r = l + length - 1
        best = None
        for k in range(l, r + 1):
            left = f[l][k - 1] if k > l else 0
            right = f[k + 1][r] if k < r else 0
            v = left + right
            if best is None or v < best:
                best = v
        f[l][r] = best + pre[r + 1] - pre[l]
ans = f[0][n - 1]
first = -1
for k in range(n):
    left = f[0][k - 1] if k > 0 else 0
    right = f[k + 1][n - 1] if k < n - 1 else 0
    if left + right + pre[n] == ans:
        first = k + 1
        break
print(ans)
print(first)
