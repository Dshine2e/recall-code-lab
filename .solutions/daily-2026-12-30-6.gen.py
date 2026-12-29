import random

random.seed(6302026)
n = 200000
lines = [str(n)]
for i in range(n):
    if i < n // 2:
        lines.append(f"R {random.randint(1, 10**9)}")
    else:
        lines.append(f"{random.choice('LLR')} {random.randint(1, 10**9)}")
print("\n".join(lines))
