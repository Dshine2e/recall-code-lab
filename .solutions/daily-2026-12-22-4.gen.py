import random

random.seed(20261222)
n = 200000
names = ["".join(random.choice("abcdefghij") for _ in range(random.randint(1, 10))) for _ in range(30000)]
print(n)
lines = []
for i in range(n):
    r = random.random()
    if r < 0.6:
        parts = []
        for u in "dhms":
            if random.random() < 0.8:
                parts.append(f"{random.randint(0, 1000000)}{u}")
        if not parts:
            parts = ["1000000s"]
        dur = "".join(parts)
    elif r < 0.8:
        dur = "".join(random.choice("0123456789dhmsx") for _ in range(30))
    else:
        dur = "9" * 29 + "d"
    lines.append(f"{random.choice(names)} {dur}")
print("\n".join(lines))
