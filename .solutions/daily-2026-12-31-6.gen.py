import random

random.seed(202612316)
n, m = 200000, 200000
print(n, m)
print(" ".join(str(random.randint(999000, 1000000)) for _ in range(n)))
lines = []
# 한 줄로 길게 이어진 큰 연합(깊은 탐색) + 무작위 쌍
for i in range(1, 120001):
    lines.append(f"{i} {i + 1}")
while len(lines) < m:
    a = random.randint(120002, n)
    b = random.randint(120002, n)
    if a != b:
        lines.append(f"{a} {b}")
print("\n".join(lines))
