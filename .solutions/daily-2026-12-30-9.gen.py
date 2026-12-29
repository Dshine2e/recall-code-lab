import random

random.seed(9302026)
n = 200000
ids = list(range(1, n + 1))
random.shuffle(ids)
lines = [str(n)]
for i in range(1, n):
    # 앞쪽 절반은 긴 사슬(깊은 트리), 뒤쪽 절반은 아무 정점에나 붙임
    p = i - 1 if i < n // 2 else random.randrange(i)
    lines.append(f"{ids[i]} {ids[p]} {random.randint(1, 10**9)}")
print("\n".join(lines))
