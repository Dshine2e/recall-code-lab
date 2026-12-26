# 최대 크기: 블록 200,000 개, 오르는 흐름에 잡음을 섞어 길이 묶음마다 후보가 많고 같은 크기도 자주 나온다
import random
random.seed(9272026)
n = 200000
a = [min(1000000000, max(1000, i * 4000 + random.randint(-3000000, 3000000)) // 1000 * 1000) for i in range(n)]
print(n)
print(' '.join(map(str, a)))
