import random

random.seed(12129)
n = q = 200000
c = [random.randint(0, 10**9) for _ in range(n)]
out = [f"{n} {q}", " ".join(map(str, c))]
for k in range(q):
    r = random.random()
    if r < 0.45:
        # 큰 상자: 자주 실패하거나 멀리까지 찾아가야 한다
        out.append(f"1 {random.randint(1, n)} {random.randint(9 * 10**8, 10**9)}")
    elif r < 0.85:
        out.append(f"1 {random.randint(1, n)} {random.randint(1, 10**9)}")
    elif r < 0.95:
        out.append(f"2 {random.randint(1, n)} {random.randint(0, 10**9)}")
    else:
        # 같은 선반에 계속 더해 32비트를 넘게 만든다
        out.append(f"2 7 {10**9}")
print("\n".join(out))
