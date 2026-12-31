import sys
from collections import deque

data = sys.stdin.buffer.read().split()
n, w, c = int(data[0]), int(data[1]), int(data[2])
q = deque()
rejected = []
acc = 0
for i in range(n):
    t = int(data[3 + i])
    while q and q[0] <= t - w:
        q.popleft()
    if len(q) < c:
        q.append(t)
        acc += 1
    else:
        rejected.append(i + 1)
print(acc)
print(" ".join(map(str, rejected)) if rejected else "NONE")
