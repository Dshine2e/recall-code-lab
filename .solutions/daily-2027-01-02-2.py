n, m = map(int, input().split())
grid = [list(map(int, input().split())) for _ in range(n)]
col = [0] * m
out = []
for row in grid:
    out.append(' '.join(map(str, row + [sum(row)])))
    for j in range(m):
        col[j] += row[j]
total = sum(col)
out.append(' '.join(map(str, col + [total])))
best_c = 0
for j in range(m):
    if col[j] > col[best_c]:
        best_c = j
rows = [sum(r) for r in grid]
best_r = 0
for i in range(n):
    if rows[i] > rows[best_r]:
        best_r = i
out.append(f"{best_c + 1} {best_r + 1}")
print('\n'.join(out))
