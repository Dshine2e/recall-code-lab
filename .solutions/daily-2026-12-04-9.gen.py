import random

random.seed(9120426)
N = 16
print(N)
for i in range(N):
    # 값을 몇 가지로만 두어 최적 배정이 아주 많이 나오게(경우의 수가 32비트를 넘도록)
    print(" ".join(str(10**9 if random.random() < 0.9 else -1) for _ in range(N)))
