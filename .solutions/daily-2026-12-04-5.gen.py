import random

random.seed(5120426)
ELS = ["H", "He", "C", "Ca", "Cl", "N", "Na", "O", "Fe", "Zn", "S", "Si"] + [chr(c) for c in range(65, 91)]


def term():
    parts = [str(random.randint(1, 1000)) if random.random() < 0.7 else ""]
    for _ in range(random.randint(1, 3)):
        el = random.choice(ELS)
        parts.append(el + (str(random.randint(1, 1000)) if random.random() < 0.8 else ""))
    return "".join(parts)


half = []
length = 0
while length < 99000:
    t = term()
    half.append(t)
    length += len(t) + 1
left = "+".join(half)
right = "+".join(half[::-1])
# 한 항만 살짝 바꿔 균형이 깨지게
right = "1000Zn1000+" + right
line = left + "=" + right
assert len(line) <= 200000
print(line)
