import sys

MOD = 1_000_000_007


def main():
    s = sys.stdin.readline().strip()
    pair = {')': '(', ']': '['}
    mult = {'(': 2, '[': 3}
    # 칸마다 [여는 괄호, 안쪽 점수 합, 안쪽이 비었는지]
    stack = [['#', 0, True]]
    for c in s:
        if c in mult:
            stack.append([c, 0, True])
        else:
            if len(stack) == 1 or stack[-1][0] != pair[c]:
                print(-1)
                return
            op, inner, empty = stack.pop()
            v = 1 if empty else inner * mult[op] % MOD
            top = stack[-1]
            top[1] = (top[1] + v) % MOD
            top[2] = False
    if len(stack) != 1:
        print(-1)
        return
    print(stack[0][1])


main()
