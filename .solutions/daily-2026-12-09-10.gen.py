import random

random.seed(2026120910)
n = m = 1000
# 두 글자만 써서 같은 길이의 갈래가 많이 생기게 한다(개수가 나머지 연산을 거치도록)
a = "".join(random.choice("ab") for _ in range(n))
b = "".join(random.choice("ab") for _ in range(m))
print(a)
print(b)
