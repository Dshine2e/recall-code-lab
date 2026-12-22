# 측정기 이름 몇 개에 기록이 몰리게 해서 이름마다 목록이 길어지게 하고, 시각은 모두 다르게 섞는다
import random

random.seed(2026122307)
N = Q = 200000
names = ["".join(random.choice("abcdefghijklmnopqrstuvwxyz") for _ in range(10)) for _ in range(50)]
times = random.sample(range(1, 1000000001), N)
lines = [str(N)]
for t in times:
    lines.append(f"{random.choice(names)} {t} {random.randint(-1000000000, 1000000000)}")
lines.append(str(Q))
for _ in range(Q):
    nm = random.choice(names) if random.random() < 0.95 else "zzzzzzzzzz"
    lines.append(f"{nm} {random.randint(0, 1000000000)}")
print("\n".join(lines))
