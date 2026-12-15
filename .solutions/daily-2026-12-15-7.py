import sys

def main():
    data = sys.stdin.read().split()
    n, k = int(data[0]), int(data[1])
    s = data[2]
    best, start, cnt = 0, 0, 0
    left = 0
    miss = 0
    for right in range(n):
        if s[right] == 'X':
            miss += 1
        while miss > k:
            if s[left] == 'X':
                miss -= 1
            left += 1
        length = right - left + 1
        if length > best:
            best, start, cnt = length, left + 1, 1
        elif length == best and length > 0:
            cnt += 1
    print(best, start, cnt)

main()
