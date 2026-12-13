import random

random.seed(202612135)
q = 200000
out = [str(q)]
for i in range(q):
    r = random.random()
    # 앞쪽 절반은 넣기를 많이 해서 줄을 길게, 뒤쪽은 빼기를 섞기
    if i < q // 2:
        c = random.choice([1, 2, 2, 3, 3, 5])
    else:
        c = random.choice([1, 2, 3, 4, 5, 5, 6])
    if c <= 3:
        out.append(f"{c} {random.randint(1, 10**9)}")
    else:
        out.append(str(c))
print("\n".join(out))
