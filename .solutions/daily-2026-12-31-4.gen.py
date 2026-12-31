import random

random.seed(20261231)
L, P, K, T = 200000, 100000, 1000000000, 200000
jump = [0] + [random.randint(1, L - 1) if random.random() < 0.3 else 0 for _ in range(L - 1)]
dice = [random.randint(1, 6) for _ in range(T)]
print(L, P, K, T)
print(" ".join(map(str, jump)))
print(" ".join(map(str, dice)))
