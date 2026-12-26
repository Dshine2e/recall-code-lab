import sys
data = sys.stdin.buffer.read().split()
n = int(data[0])
s = [int(x) for x in data[1:2 * n + 1:2]]
e = [int(x) for x in data[2:2 * n + 2:2]]
order = sorted(range(n), key=lambda i: s[i])
grp = [0] * n
sizes = []
end = -1
for i in order:
    if not sizes or s[i] >= end:
        sizes.append(0)
        end = e[i]
    else:
        end = max(end, e[i])
    sizes[-1] += 1
    grp[i] = len(sizes)
best = 0
for g in range(len(sizes)):
    if sizes[g] > sizes[best]:
        best = g
print(len(sizes))
print(' '.join(map(str, grp)))
print(best + 1, sizes[best])
