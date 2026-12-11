import random

random.seed(20261211)
N = 200000
G = 963761198400  # 약수가 아주 많은 1e12 이하의 수
vals = [7 + G * random.randint(0, 1) for _ in range(N)]
vals[0], vals[1] = 7, 7 + G
print(N)
print(" ".join(map(str, vals)))
