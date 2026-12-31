import random

random.seed(2027010106)
n, w, c = 200000, 1000, 50
t = 1
ts = []
for i in range(n):
    if random.random() < 0.02:
        t += random.randint(0, 3000)
    else:
        t += random.randint(0, 20)
    ts.append(min(t, 10 ** 9))
print(n, w, c)
print("\n".join(map(str, ts)))
