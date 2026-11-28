import sys

def bill(u):
    total = 0
    # 1~200
    total += min(u, 200) * 100
    if u > 200:
        total += (min(u, 400) - 200) * 200
    if u > 400:
        total += (u - 400) * 300
    return total

data = sys.stdin.read().split()
n = int(data[0])
us = list(map(int, data[1:1 + n]))
bills = [bill(u) for u in us]
best = 0
for i in range(n):
    if bills[i] > bills[best]:
        best = i
out = [str(b) for b in bills]
out.append(f"{sum(bills)} {best + 1}")
print("\n".join(out))
