import random

# 뱀 모양으로 이어진 낮은 길(높이 차 0~3)과 높은 벽(10^9 근처)으로 긴 최단 경로를 만든다.
random.seed(5)
r = c = 500
d = 3
rows = []
for i in range(r):
    row = []
    for j in range(c):
        wall = i < r - 1 and ((i % 4 == 1 and j != c - 1) or (i % 4 == 3 and j != 0))
        row.append(random.randint(999999990, 1000000000) if wall else random.randint(0, 3))
    rows.append(" ".join(map(str, row)))
print(r, c, d)
print("\n".join(rows))
