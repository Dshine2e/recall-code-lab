import random

random.seed(9120612)
n = q = 200000
lines = [f"{n} {q}"]
# 앞쪽은 긴 사슬(차이가 32비트를 넘도록 큰 양수), 가끔 모순 기록, 뒤쪽은 무작위 기록과 질문
for i in range(q):
    if i < 120000:
        a = i + 1
        b = a + 1
        if random.random() < 0.02:
            lines.append(f"1 {a} {b} {random.randint(-10**6, 10**6)}")
        else:
            lines.append(f"1 {a} {b} {random.randint(900000, 10**6)}")
    elif i % 2 == 0:
        a, b = random.randint(1, n), random.randint(1, n)
        lines.append(f"1 {a} {b} {random.randint(-10**6, 10**6)}")
    else:
        a, b = random.randint(1, 130000), random.randint(1, 130000)
        lines.append(f"2 {a} {b}")
print("\n".join(lines))
