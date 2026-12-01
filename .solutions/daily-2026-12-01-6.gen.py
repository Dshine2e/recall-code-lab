import random
random.seed(2026120106)
n = 200000
T = 10**9
# 끝까지 이어지는 짧은 근무 사슬 10만 개 + 무작위 근무 10만 개: 수만 번 골라야 한다
lines = []
for k in range(0, T, 10000):
    lines.append(f"{k} {min(T, k + 10000 + random.randint(0, 3000))}")
while len(lines) < n:
    s = random.randint(0, T - 1)
    e = min(T, s + random.randint(1, 15000))
    lines.append(f"{s} {e}")
random.shuffle(lines)
print(n, T)
print("\n".join(lines))
