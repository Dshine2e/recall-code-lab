import sys


def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    stack = []
    deepest = 0
    for i in range(1, n + 1):
        tok = data[i]
        if tok.startswith("</"):
            name = tok[2:-1]
            if not stack or stack[-1] != name:
                print(f"ERROR {i}")
                return
            stack.pop()
        else:
            closing_self = tok.endswith("/>")
            name = tok[1:-2] if closing_self else tok[1:-1]
            if stack and stack[-1] == name:
                print(f"ERROR {i}")
                return
            deepest = max(deepest, len(stack) + 1)
            if not closing_self:
                stack.append(name)
    if stack:
        print(f"UNCLOSED {len(stack)}")
    else:
        print(f"OK {deepest}")


main()
