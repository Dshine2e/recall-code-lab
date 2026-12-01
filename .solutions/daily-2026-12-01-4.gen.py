import random
random.seed(2026120104)
n = 200000
# 길이가 다양한 연속 묶음 여러 개 + 중복 + 흩어진 값
vals = []
start = -10**9
while len(vals) < n - 20000:
    ln = random.randint(1, 3000)
    vals.extend(range(start, start + ln))
    start += ln + random.randint(2, 50)
vals = vals[:n - 20000]
vals += random.choices(vals, k=10000)
vals += [random.randint(-10**9, 10**9) for _ in range(10000)]
random.shuffle(vals)
print(n)
print(" ".join(map(str, vals)))
