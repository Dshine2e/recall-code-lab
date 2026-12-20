import random

random.seed(6)
r = c = 500
print(r, c)
for i in range(r):
    print("".join("#" if random.random() < 0.45 else "." for _ in range(c)))
