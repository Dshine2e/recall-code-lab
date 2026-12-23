import random
random.seed(20261224)
N = 200000
letters = "abcXYZ._-"
names = set()
while len(names) < N:
    parts = []
    L = 0
    while L < 24:
        if random.random() < 0.5:
            k = random.randint(1, 6)
            t = ''.join(random.choice('0123456789') for _ in range(k))
        else:
            k = random.randint(1, 4)
            t = ''.join(random.choice(letters) for _ in range(k))
        parts.append(t)
        L += len(t)
        if random.random() < 0.3:
            break
    s = ''.join(parts)[:30]
    names.add(s)
names = list(names)
random.shuffle(names)
print(N)
print('\n'.join(names))
