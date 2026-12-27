import random

random.seed(20261228)
n = 200000
paths = ["/" + "/".join("".join(random.choice("abcde") for _ in range(random.randint(1, 4))) for _ in range(random.randint(1, 3))) for _ in range(3000)]
names = ["qty", "page", "id", "sort", "q"]
print(n)
lines = []
for _ in range(n):
    r = random.random()
    p = random.choice(paths)
    if r < 0.6:
        pieces = [f"{random.choice(names)}={random.randint(0, 999999999)}" for _ in range(random.randint(1, 3))]
        s = p + "?" + "&".join(pieces)
    elif r < 0.75:
        s = p
    else:
        s = "".join(random.choice("ab/?&=09") for _ in range(random.randint(1, 50)))
    lines.append(s[:50])
print("\n".join(lines))
