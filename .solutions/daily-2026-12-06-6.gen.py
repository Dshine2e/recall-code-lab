import random

random.seed(6120612)
R = C = 1000
rows = []
for i in range(R):
    row = []
    for j in range(C):
        # 큰 원형 섬들 안에 물웅덩이가 생기도록 섞기
        if (i // 50 + j // 50) % 2 == 0:
            row.append('#' if random.random() < 0.72 else '.')
        else:
            row.append('.' if random.random() < 0.6 else '#')
    rows.append("".join(row))
print(R, C)
print("\n".join(rows))
