n = int(input())
h = list(map(int, input().split()))

best_hi = best_lo = None
for i in range(n):
    j = (i + 1) % n
    d = abs(h[i] - h[j])
    if best_hi is None or d > best_hi[0]:
        best_hi = (d, i + 1, j + 1)
    if best_lo is None or d < best_lo[0]:
        best_lo = (d, i + 1, j + 1)

print(*best_hi)
print(*best_lo)
