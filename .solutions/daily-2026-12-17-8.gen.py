import random
random.seed(888)
n = 200000
a = [random.randint(0, 10**9) for _ in range(n)]
b = [random.randint(0, 10**9) for _ in range(n)]
diff = sum(a) - sum(b)
if diff < 0:
    b_fix = -diff
    i = 0
    while b_fix > 0:
        take = min(b[i], b_fix)
        b[i] -= take
        b_fix -= take
        i += 1
print(n)
print(" ".join(map(str, a)))
print(" ".join(map(str, b)))
