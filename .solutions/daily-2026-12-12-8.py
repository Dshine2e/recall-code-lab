import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    a = list(map(int, data[1:1 + n]))
    left = [1] * n
    for i in range(1, n):
        if a[i] > a[i - 1]:
            left[i] = left[i - 1] + 1
    right = [1] * n
    for i in range(n - 2, -1, -1):
        if a[i] > a[i + 1]:
            right[i] = right[i + 1] + 1
    total = 0
    top = 0
    for i in range(n):
        v = left[i] if left[i] > right[i] else right[i]
        total += v
        if v > top:
            top = v
    print(total, top)


main()
