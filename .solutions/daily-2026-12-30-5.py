import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    h = list(map(int, data[1:1 + n]))
    stack = []  # 지금까지의 최저 고도를 새로 낮춘 지점(고도가 엄격히 줄어듦)
    for i in range(n):
        if not stack or h[i] < h[stack[-1]]:
            stack.append(i)
    best = 0
    best_i = -1
    for j in range(n - 1, -1, -1):
        while stack and h[stack[-1]] <= h[j]:
            i = stack.pop()
            w = j - i
            if w > best or (w == best and w > 0 and i < best_i):
                best = w
                best_i = i
    if best == 0:
        print(0)
        print(-1, -1)
    else:
        print(best)
        print(best_i + 1, best_i + best + 1)


main()
