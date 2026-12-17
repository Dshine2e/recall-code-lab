s = input().strip()
caps = False
res = []
flipped = 0
for ch in s:
    if ch == '^':
        caps = not caps
    elif caps and ch.isalpha():
        res.append(ch.swapcase())
        flipped += 1
    else:
        res.append(ch)
print(''.join(res))
print(flipped)
