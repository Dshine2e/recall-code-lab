import random
random.seed(2026122610)
n = 100
items = [(random.randint(1, 10**9), random.randint(1, 300)) for _ in range(n - 5)]
items += [(10**9, 300)] * 5
random.shuffle(items)
W = sum(w for w, _ in items) // 2
print(n, W)
print("\n".join(f"{w} {v}" for w, v in items))
