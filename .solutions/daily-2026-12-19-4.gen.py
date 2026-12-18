import random
random.seed(2026121904)
n, L, T = 200000, 1000000000, 300000000
ps = random.sample(range(1, L), n)
print(n, L, T)
print("\n".join(f"{p} {random.choice('LR')}" for p in ps))
