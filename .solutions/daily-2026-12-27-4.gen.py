# 최대 크기: SCV 를 되풀이해 같은 키가 아주 많이 나오게 하고(개수가 int 범위를 넘음) 뒤쪽은 무작위
import random
random.seed(20261227)
n = 200000
s = ['SCV'[i % 3] for i in range(150000)] + [random.choice('SCV') for _ in range(n - 150000)]
print(n)
print(''.join(s))
