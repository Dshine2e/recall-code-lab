import random
random.seed(61210)
# 길이 200000: 앞 절반은 깊게 중첩(여는 괄호 70000개), 뒤는 무작위 올바른 괄호열
n = 200000
out = []
opens = []
deep = 70000
for _ in range(deep):
    c = random.choice('([')
    out.append(c)
    opens.append(c)
remain = n - deep
while len(out) < n:
    left = n - len(out)
    if opens and (left <= len(opens) or random.random() < 0.5):
        c = opens.pop()
        out.append(')' if c == '(' else ']')
    else:
        c = random.choice('([')
        out.append(c)
        opens.append(c)
print(''.join(out))
