import random
random.seed(202612256)
N = 200000
names = ["div", "span", "section", "article", "ul", "li", "table", "tr", "td", "abcdefghij"]
toks = []
stack = []
# 올바른 문서: 깊게 들어갔다 나오기를 되풀이하고 끝에서 모두 닫는다
while len(toks) + len(stack) < N:
    r = random.random()
    room = N - len(toks) - len(stack)
    if stack and (r < 0.35 or room < 2):
        toks.append(f"</{stack.pop()}>")
    elif r < 0.45:
        cand = [x for x in names if not stack or x != stack[-1]]
        toks.append(f"<{random.choice(cand)}/>")
    elif room >= 2:
        cand = [x for x in names if not stack or x != stack[-1]]
        nm = random.choice(cand)
        stack.append(nm)
        toks.append(f"<{nm}>")
while stack:
    toks.append(f"</{stack.pop()}>")
print(len(toks))
print("\n".join(toks))
