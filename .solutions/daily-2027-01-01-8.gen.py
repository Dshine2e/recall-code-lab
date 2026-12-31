import random

random.seed(2027010108)
n, k = 200000, 777
diff = [0] * (n + 1)
for _ in range(60000):
    st = random.randint(0, n - k)
    diff[st] ^= 1
    diff[st + k] ^= 1
cur = 0
s = []
for i in range(n):
    cur ^= diff[i]
    s.append("0" if cur else "1")
print(n, k)
print("".join(s))
