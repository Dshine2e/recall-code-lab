import random

random.seed(202612228)
n = 200000
print(n)
print("\n".join(f"{random.randint(1, 1000)} {random.randint(1, 1000)}" for _ in range(n)))
