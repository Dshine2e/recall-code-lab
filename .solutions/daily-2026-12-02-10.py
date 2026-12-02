import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, w = data[0], data[1]
    L = data[2:2 + n]
    INF = float("inf")
    cost = [0] * (n + 1)
    lines = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        bc, bl = INF, INF
        width = -1
        for j in range(i, n):
            width += L[j] + 1
            if width > w:
                break
            if j == n - 1:
                c, l = 0, 1
            else:
                c = cost[j + 1] + (w - width) * (w - width)
                l = lines[j + 1] + 1
            if c < bc or (c == bc and l < bl):
                bc, bl = c, l
        cost[i], lines[i] = bc, bl
    print(cost[0], lines[0])

main()
