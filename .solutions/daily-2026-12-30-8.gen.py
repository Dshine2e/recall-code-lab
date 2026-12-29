import random

random.seed(8302026)
m, l = 40000, 5
lines = [f"{m} {l}"]
base = [[random.randint(1, 5) for _ in range(l)] for _ in range(300)]
for _ in range(m):
    pat = random.choice(base)
    # 꼴을 유지하는 증가 함수로 값을 바꿔 크게 만든다
    vals = sorted(random.sample(range(1, 10**9 + 1), 5))
    lines.append(" ".join(str(vals[p - 1]) for p in pat))
print("\n".join(lines))
