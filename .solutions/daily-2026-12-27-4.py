import sys
data = sys.stdin.read().split()
n = int(data[0])
s = data[1]
first = {(0, 0): 0}
seen = {(0, 0): 1}
a = b = 0
total = 0
best = 0
start = -1
for j in range(1, n + 1):
    ch = s[j - 1]
    if ch == 'S':
        a += 1
    elif ch == 'C':
        a -= 1
        b += 1
    else:
        b -= 1
    key = (a, b)
    c = seen.get(key, 0)
    total += c
    seen[key] = c + 1
    if key in first:
        if j - first[key] > best:
            best = j - first[key]
            start = first[key] + 1
    else:
        first[key] = j
print(total)
print(-1 if best == 0 else "%d %d" % (best, start))
