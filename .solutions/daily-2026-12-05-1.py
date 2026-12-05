n = int(input())
xs = sorted(map(int, input().split()))
best = -1
cnt = 0
for i in range(1, n):
    g = xs[i] - xs[i - 1]
    if g > best:
        best, cnt = g, 1
    elif g == best:
        cnt += 1
print(*xs)
print(best, cnt)
