s = input().strip()
h = 0
mountains = 0
valleys = 0
best = 0
best_step = 0
for i, c in enumerate(s, 1):
    if c == 'U':
        h += 1
        if h == 0:
            valleys += 1
    else:
        h -= 1
        if h == 0:
            mountains += 1
    if h > best:
        best = h
        best_step = i
print(mountains)
print(valleys)
print(best, best_step)
