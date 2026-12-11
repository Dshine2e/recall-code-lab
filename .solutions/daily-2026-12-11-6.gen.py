import random

random.seed(611)
N = M = 1000
rows = []
for r in range(N):
    row = []
    for c in range(M):
        # 왼쪽 절반은 구불구불한 큰 섬, 오른쪽 절반은 작은 섬이 많은 바다
        if c < M // 2:
            row.append("#" if (r % 4 != 1 or c == (0 if r % 8 == 1 else M // 2 - 1)) else ".")
        else:
            row.append("#" if random.random() < 0.45 else ".")
    rows.append("".join(row))
print(N, M)
print("\n".join(rows))
