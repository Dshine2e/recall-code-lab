import random
random.seed(20261218)
t, s = 100000, 200000
times = sorted(random.randint(0, 300) for _ in range(s))
lines = [f"{t} {s}"]
for tm in times:
    team = random.randint(1, 3000) if random.random() < 0.7 else random.randint(1, t)
    prob = chr(65 + random.randint(0, 25))
    res = "AC" if random.random() < 0.3 else "WA"
    lines.append(f"{tm} {team} {prob} {res}")
print("\n".join(lines))
