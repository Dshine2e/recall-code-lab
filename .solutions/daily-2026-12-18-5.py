import sys
from collections import deque


def main():
    data = sys.stdin.buffer.read().split()
    n, k = int(data[0]), int(data[1])
    a = list(map(int, data[2:2 + n]))
    mx = deque()
    mn = deque()
    best_hi, pos_hi = -1, 0
    best_lo, pos_lo = None, 0
    for i in range(n):
        v = a[i]
        while mx and a[mx[-1]] <= v:
            mx.pop()
        mx.append(i)
        while mn and a[mn[-1]] >= v:
            mn.pop()
        mn.append(i)
        start = i - k + 1
        if mx[0] < start:
            mx.popleft()
        if mn[0] < start:
            mn.popleft()
        if start >= 0:
            d = a[mx[0]] - a[mn[0]]
            if d > best_hi:
                best_hi, pos_hi = d, start + 1
            if best_lo is None or d < best_lo:
                best_lo, pos_lo = d, start + 1
    print(best_hi, pos_hi)
    print(best_lo, pos_lo)


main()
