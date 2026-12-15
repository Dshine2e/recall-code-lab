import sys

data = sys.stdin.read().split()
n, m, k = int(data[0]), int(data[1]), int(data[2])
grid = data[3:3 + n]
total = 0
first = None
best_row, best_cnt = -1, 0
for r in range(n):
    cnt = 0
    for c in range(m - k + 1):
        if all(grid[r][c + t] == '.' for t in range(k)):
            cnt += 1
            if first is None:
                first = (r + 1, c + 1)
    total += cnt
    if cnt > best_cnt:
        best_cnt, best_row = cnt, r + 1
print(total)
if first is None:
    print(-1)
    print(-1)
else:
    print(first[0], first[1])
    print(best_row, best_cnt)
