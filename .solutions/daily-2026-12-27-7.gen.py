# 최대 크기: 예약 200,000 개, 짧은 예약이 많아 덩어리가 많이 생기고 맞닿는 예약도 섞인다
import random
random.seed(7271227)
n = 200000
print(n)
out = []
for i in range(n):
    if i % 5 == 0:
        a = random.randint(0, 999000000)
        b = a + random.randint(1, 3000)
    else:
        a = (i // 5) * 4000
        b = a + random.choice([1000, 3000, 4000])
    out.append('%d %d' % (a, b))
print('\n'.join(out))
