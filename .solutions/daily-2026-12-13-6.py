import sys

def main():
    data = sys.stdin.buffer.read().split()
    n, s = int(data[0]), int(data[1])
    a = list(map(int, data[2:2 + n]))
    best, cnt, start = 0, 0, 0
    left = 0
    total = 0
    for right in range(n):
        total += a[right]
        if total < s:
            continue
        while total - a[left] >= s:
            total -= a[left]
            left += 1
        length = right - left + 1
        if best == 0 or length < best:
            best, cnt, start = length, 1, left + 1
        elif length == best:
            cnt += 1
    if best == 0:
        print(0)
    else:
        print(best, cnt, start)

main()
