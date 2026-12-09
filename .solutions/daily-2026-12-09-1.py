import sys

def main():
    lines = sys.stdin.read().split("\n")
    target = lines[0].strip()
    record = lines[1].strip()
    typed = []
    wasted = 0
    for ch in record:
        if ch == "<":
            if typed:
                typed.pop()
            else:
                wasted += 1
        else:
            typed.append(ch)
    text = "".join(typed)
    wrong = 0
    for i in range(max(len(text), len(target))):
        if i >= len(text) or i >= len(target) or text[i] != target[i]:
            wrong += 1
    print(text if text else "EMPTY")
    print(wasted)
    print(wrong)

main()
