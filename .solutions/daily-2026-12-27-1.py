s = input().strip()
x = y = 0
back = 0
best = -1
best_step = 0
for i, ch in enumerate(s, 1):
    if ch == 'N':
        y += 1
    elif ch == 'S':
        y -= 1
    elif ch == 'E':
        x += 1
    else:
        x -= 1
    if x == 0 and y == 0:
        back += 1
    d = abs(x) + abs(y)
    if d > best:
        best = d
        best_step = i
print(x, y)
print(back)
print(best, best_step)
