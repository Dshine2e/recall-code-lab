import random

random.seed(7120008)
n = 200000
parts = []
while len(parts) < n - 1:
    ch = random.choice("<>")
    parts.extend([ch] * random.randint(1, 50))
print(n)
print("".join(parts[:n - 1]))
