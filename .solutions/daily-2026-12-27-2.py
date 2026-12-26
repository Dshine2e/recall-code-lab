import sys
data = sys.stdin.read().split()
r, c = int(data[0]), int(data[1])
vals = list(map(int, data[2:2 + r * c]))
layers = (min(r, c) + 1) // 2
cnt = [0] * layers
tot = [0] * layers
for i in range(r):
    for j in range(c):
        k = min(i, j, r - 1 - i, c - 1 - j)
        cnt[k] += 1
        tot[k] += vals[i * c + j]
best = 0
for k in range(layers):
    print(cnt[k], tot[k])
    if tot[k] > tot[best]:
        best = k
print(best + 1)
