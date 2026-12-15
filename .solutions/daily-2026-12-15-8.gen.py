import random

random.seed(2026121508)
n = 200
L = 10**9
# 긴 가로 울타리 100개와 긴 세로 울타리 100개가 서로 많이 교차해 닫힌 영역이 많이 생기게 한다
# 끝점 좌표가 모두 달라 서로 다른 x, y 가 약 300개씩 된다
pool = random.sample(range(-L, L + 1), 1200)
ys_h = pool[0:100]
xs_v = pool[100:200]
ends = pool[200:600]
print(n)
out = []
for i in range(100):
    a = -L + abs(ends[2 * i]) % (L // 10)
    b = L - abs(ends[2 * i + 1]) % (L // 10)
    out.append(f"{a} {ys_h[i]} {b} {ys_h[i]}")
for i in range(100):
    a = -L + abs(ends[200 + 2 * i]) % (L // 10)
    b = L - abs(ends[201 + 2 * i]) % (L // 10)
    out.append(f"{xs_v[i]} {a} {xs_v[i]} {b}")
random.shuffle(out)
print("\n".join(out))
