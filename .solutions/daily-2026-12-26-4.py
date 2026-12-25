import sys
data = sys.stdin.buffer.read().split()
n, k = int(data[0]), int(data[1])
a = data[2:2 + n]
seen = set()
dup = set()
for t in a:
    x = int(t)
    if x in seen:
        dup.add(x)
    else:
        seen.add(x)
if k == 0:
    good = dup
else:
    good = [v for v in seen if v + k in seen]
print(len(good))
if good:
    v = min(good)
    print(v, v + k)
else:
    print(-1)
