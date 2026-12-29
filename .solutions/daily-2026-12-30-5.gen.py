import random

random.seed(5302026)
n = 200000
# 전체적으로 내려가다가 조금씩 오르내리는 고도: 스택이 길어지고 답이 끝 쪽에서 나오게
h = []
cur = 10**9
for i in range(n):
    cur -= random.randint(0, 9000)
    cur = max(cur, 1)
    h.append(min(10**9, cur + random.randint(0, 20000)))
print(n)
print(" ".join(map(str, h)))
