import sys
data = sys.stdin.read().split()
x1, y1, x2, y2 = map(int, data[:4])
lx, rx = min(x1, x2), max(x1, x2)
ly, ry = min(y1, y2), max(y1, y2)
n = int(data[4])
cnt = {"IN": 0, "EDGE": 0, "OUT": 0}
lines = []
for i in range(n):
    x = int(data[5 + 2 * i]); y = int(data[6 + 2 * i])
    if x < lx or x > rx or y < ly or y > ry:
        r = "OUT"
    elif x == lx or x == rx or y == ly or y == ry:
        r = "EDGE"
    else:
        r = "IN"
    cnt[r] += 1
    lines.append(r)
lines.append(f"{cnt['IN']} {cnt['EDGE']} {cnt['OUT']}")
print("\n".join(lines))
