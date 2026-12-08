import random

random.seed(20261208)
n = 200000
names = []
for i in range(1, 60001):
    names.append("ab" + str(i))
for _ in range(80000):
    names.append("ab")
for _ in range(60000 - 1):
    names.append(random.choice(["x", "x1", "y", "q9", "ab1", "zz"]) + random.choice(["", "", str(random.randint(1, 9))]))
names.append("ab")
print(n)
print("\n".join(names))
