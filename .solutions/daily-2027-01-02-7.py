import sys
from bisect import bisect_right
data = sys.stdin.buffer.read().split()
n, q = int(data[0]), int(data[1])
p = sorted(map(int, data[2:2 + n]))
pre = [0] * (n + 1)
for i in range(n):
    pre[i + 1] = pre[i] + p[i]
out = []
for k in range(q):
    b = int(data[2 + n + k])
    cnt = bisect_right(pre, b) - 1
    out.append(f"{cnt} {pre[cnt]}")
print('\n'.join(out))
