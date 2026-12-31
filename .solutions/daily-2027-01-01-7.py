import sys

data = sys.stdin.buffer.read().split()
n = int(data[0])
ev = []
for i in range(n):
    s, e = int(data[1 + 2 * i]), int(data[2 + 2 * i])
    ev.append((s, 1))
    ev.append((e, -1))
ev.sort()
cur = 0
best = 0
length = 0
i = 0
m = len(ev)
while i < m:
    t = ev[i][0]
    while i < m and ev[i][0] == t:
        cur += ev[i][1]
        i += 1
    if i < m:
        seg = ev[i][0] - t
        if cur > best:
            best = cur
            length = seg
        elif cur == best:
            length += seg
print(best)
print(length)
