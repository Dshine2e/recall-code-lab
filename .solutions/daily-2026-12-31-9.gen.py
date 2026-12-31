import random

random.seed(202612319)
# 가장 큰 크기: 글자 종류를 둘로 줄여 가능한 상태가 많이 남도록 섞는다
a = "".join(random.choice("ab") for _ in range(1000))
b = "".join(random.choice("ab") for _ in range(1000))
x, y, c = 0, 0, []
while x < 1000 or y < 1000:
    if y >= 1000 or (x < 1000 and random.random() < 0.5):
        c.append(a[x])
        x += 1
    else:
        c.append(b[y])
        y += 1
print(a)
print(b)
print("".join(c))
