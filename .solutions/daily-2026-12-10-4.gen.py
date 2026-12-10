import random
random.seed(20261210)
LIMIT = 200000
CH = "abcxyzABQ0129.-"
parts = []
total = 0
while True:
    r = random.random()
    if r < 0.1:
        f = ''
    elif r < 0.5:
        f = ''.join(random.choice(CH) for _ in range(random.randint(1, 8)))
    else:
        inner = ''.join(random.choice(CH + ',,""') for _ in range(random.randint(0, 8)))
        f = '"' + inner.replace('"', '""') + '"'
    add = len(f) + (1 if parts else 0)
    if total + add > LIMIT - 2:
        break
    parts.append(f)
    total += add
line = ','.join(parts)
line += ',' + 'b' * (LIMIT - len(line) - 1)
print(line)
