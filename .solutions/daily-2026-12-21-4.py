import sys

data = sys.stdin.buffer.read().split()
n, k = int(data[0]), int(data[1])
seen = {}
total = 0
for x in data[2:2 + n]:
    v = int(x)
    total += seen.get(v - k, 0)
    seen[v] = seen.get(v, 0) + 1
print(total)
