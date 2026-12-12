import random

random.seed(1212)
genres = ["g" + str(i) for i in range(150)]
pri = random.sample(genres, 100)
n = 200000
seen = set()
names = []
while len(names) < n:
    s = "".join(random.choice("abcdefghijklmnopqrstuvwxyz0123456789") for _ in range(random.randint(6, 10)))
    if s not in seen:
        seen.add(s)
        names.append(s)
out = [str(100), " ".join(pri), str(n)]
for name in names:
    g = random.choice(genres)
    v = random.randint(0, 20)
    t = "%02d:%02d:%02d" % (random.randint(9, 10), random.randint(0, 59), random.randint(0, 59))
    out.append(f"{name} {g} {v} {t}")
print("\n".join(out))
