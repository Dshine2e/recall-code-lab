import sys
data = sys.stdin.buffer.read().split()
n = int(data[0])
a = data[1:1 + n]
last = {}
twice = set()
best = -1
best_val = 0
for i in range(n):
    v = int(a[i])
    if v in last:
        twice.add(v)
        d = i - last[v]
        if best == -1 or d < best or (d == best and v < best_val):
            best = d
            best_val = v
    last[v] = i
if best == -1:
    print(-1)
else:
    print(best, best_val)
print(len(twice))
