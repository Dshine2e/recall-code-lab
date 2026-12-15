import random

random.seed(2026121506)
n = 200000
# 가능한 순서를 만든다: 무작위로 넣기/빼기를 섞어 스택 순열을 생성
out = []
st = []
nxt = 1
while len(out) < n:
    if nxt <= n and (not st or random.random() < 0.55):
        st.append(nxt)
        nxt += 1
    else:
        out.append(st.pop())
print(n)
print(" ".join(map(str, out)))
