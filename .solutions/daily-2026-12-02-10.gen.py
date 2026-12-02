import random

random.seed(10202612)
N, W = 5000, 1000
# 앞쪽 4,800개는 길이 1 과 길이 W 단어를 번갈아 두어 답이 32비트 정수 범위를 넘게 하고,
# 뒤쪽 200개는 짧은 단어라 한 줄에 여러 단어가 들어가는 경우를 넣는다
L = []
for i in range(2400):
    L += [1, W]
L += [random.randint(1, 3) for _ in range(N - len(L))]
print(N, W)
print(" ".join(map(str, L)))
