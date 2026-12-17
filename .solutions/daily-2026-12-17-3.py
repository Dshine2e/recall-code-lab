import sys
data = sys.stdin.read().split()
n, j, k = int(data[0]), int(data[1]), int(data[2])
pos = 3
rows = []
for i in range(1, n + 1):
    sc = sorted(map(int, data[pos:pos + j]))
    pos += j
    rows.append((-sum(sc[k:j - k]), i))
rows.sort()
for t, i in rows:
    print(i, -t)
