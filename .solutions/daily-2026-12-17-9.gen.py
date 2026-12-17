import random
random.seed(9917)
n = m = 200000
teams = []
for j in range(1, n):
    y = random.randint(max(1, j - random.choice([1, 50, j])), j)
    teams.append((j, y) if random.random() < 0.5 else (y, j))
random.shuffle(teams)
teams.append((random.randint(1, n - 1), random.randint(1, n - 1)))
print(n, m)
print("\n".join(f"{a} {b}" for a, b in teams))
