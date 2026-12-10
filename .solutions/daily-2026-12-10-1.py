r = input().strip()
a = b = 0
server = 'A'
served = 0
ignored = 0
hold = {'A': 0, 'B': 0}
winner = None
for i, c in enumerate(r):
    if winner is not None:
        ignored += 1
        continue
    if c == server:
        hold[server] += 1
    if c == 'A':
        a += 1
    else:
        b += 1
    if (a >= 11 or b >= 11) and abs(a - b) >= 2:
        winner = 'A' if a > b else 'B'
        continue
    served += 1
    if (a >= 10 and b >= 10) or served == 2:
        server = 'B' if server == 'A' else 'A'
        served = 0
print(a, b)
print(winner if winner else 'NONE')
print(ignored)
print(hold['A'], hold['B'])
