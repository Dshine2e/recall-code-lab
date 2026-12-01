import random
random.seed(2026120105)
n = 200000
L = 10**9
# 충전량이 작아 여러 번 멈춰야 끝까지 가는 입력
pos = sorted(random.sample(range(1, L), n))
print(n, L, 6000)
lines = []
for d in pos:
    lines.append(f"{d} {random.randint(1, 12000)}")
random.shuffle(lines)
print("\n".join(lines))
