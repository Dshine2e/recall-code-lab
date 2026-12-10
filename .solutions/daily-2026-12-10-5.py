import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    h = list(map(int, data[1:1 + n]))
    stack = []  # 아래에서 위로 갈수록 높이가 낮아지지 않게(같거나 낮게) 인덱스를 쌓음
    total = 0
    for i, x in enumerate(h):
        while stack and h[stack[-1]] < x:
            bottom = h[stack.pop()]
            if not stack:
                break
            left = stack[-1]
            depth = min(h[left], x) - bottom
            total += depth * (i - left - 1)
        stack.append(i)
    print(total)


main()
