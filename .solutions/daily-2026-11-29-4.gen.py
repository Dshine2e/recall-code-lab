import random
random.seed(20261129)
n = 200000
print(n)
names = []
for _ in range(n):
    s = []
    while True:
        if random.random() < 0.5:
            s.append("".join(random.choice("abc") for _ in range(random.randint(1, 3))))
        else:
            s.append("0" * random.randint(0, 2) + str(random.randint(0, 10 ** random.randint(1, 18))))
        if len("".join(s)) >= random.randint(3, 15):
            break
    names.append("".join(s)[:20])
print("\n".join(names))
