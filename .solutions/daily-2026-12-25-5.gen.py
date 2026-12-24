import random
random.seed(202612255)
N = 200000
a = []
# 앞 절반은 천천히 오르는 값(스택이 깊어지는 경우), 뒤 절반은 무작위와 같은 값 섞기
for i in range(N // 2):
    a.append(1000000000 - (N // 2 - i) * 3 - random.randint(0, 2))
for i in range(N // 2):
    a.append(random.choice([random.randint(1, 1000000000), 500000000, 1000000000]))
print(N)
print(" ".join(map(str, a)))
