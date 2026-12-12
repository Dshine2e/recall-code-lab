import random

random.seed(12126)
n = 200000
q = 10**8
# 아이마다 정확히 5번씩 차례가 돌아 전체 차례 수가 제약 최댓값 10^6 이 되고, 시각은 10^14 근처까지 커진다
a = sorted(random.randint(0, 10**9) for _ in range(n))
out = [f"{n} {q}"]
for x in a:
    out.append(f"{x} {random.randint(4 * 10**8 + 1, 5 * 10**8)}")
print("\n".join(out))
