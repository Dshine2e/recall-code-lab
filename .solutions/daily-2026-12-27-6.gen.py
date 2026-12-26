# 최대 크기: 사건 200,000 개, 앞 절반은 승객만 와서 승객 줄이 길게 쌓인 뒤 택시와 섞여 온다
import random
random.seed(627)
e = 200000
print(e, 1000000000, 999999999)
t = 0
lines = []
for i in range(e):
    if i < 100000:
        kind = 'P'          # 승객이 길게 줄을 선 뒤
    else:
        kind = random.choice('PT')
    t += random.randint(0, 9000)
    lines.append('%s %d' % (kind, min(t, 1000000000)))
print('\n'.join(lines))
