import sys

def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    h = list(map(int, data[1:1 + n]))
    ans = [-1] * n
    stack = []  # 아직 더 높은 탑을 못 만난 탑 번호, 높이가 줄어들지 않게 쌓임
    for j in range(2 * n):
        x = h[j % n]
        while stack and h[stack[-1]] < x:
            i = stack.pop()
            ans[i] = j - i
        if j < n:
            stack.append(j)
    sys.stdout.write(" ".join(map(str, ans)) + "\n")

main()
