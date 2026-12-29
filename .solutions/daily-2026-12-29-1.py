import sys

data = sys.stdin.read().split()
n = int(data[0])
pos = [(int(data[1 + 2 * i]), int(data[2 + 2 * i])) for i in range(n)]
cnt = [0] * n
pairs = 0
for i in range(n):
    r1, c1 = pos[i]
    for j in range(i + 1, n):
        r2, c2 = pos[j]
        if r1 == r2 or c1 == c2 or r1 - c1 == r2 - c2 or r1 + c1 == r2 + c2:
            pairs += 1
            cnt[i] += 1
            cnt[j] += 1
best = 0
for i in range(1, n):
    if cnt[i] > cnt[best]:
        best = i
print(pairs)
print(best + 1, cnt[best])
