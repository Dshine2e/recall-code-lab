import random

random.seed(20261209)
n, k = 200000, 10
# 몇 가지 소리 패턴을 섞어 같은 조각이 여러 번 나오게 한다
parts = []
total = 0
motifs = ["abcab", "zzz", "kiwi", "q"]
while total < n:
    if random.random() < 0.5:
        m = random.choice(motifs)
    else:
        m = "".join(random.choice("abcdefghijklmnopqrstuvwxyz") for _ in range(random.randint(1, 6)))
    parts.append(m)
    total += len(m)
s = "".join(parts)[:n]
print(n, k)
print(s)
