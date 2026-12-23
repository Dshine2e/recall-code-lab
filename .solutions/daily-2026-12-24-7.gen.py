import random
random.seed(7)
N = 200000
a = []
for i in range(N):
    a.append(random.choice([0, 0, 0, 1, -1]))
s = sum(a)
a[-1] -= s
print(N)
print(' '.join(map(str, a)))
