import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    a = list(map(int, data[2:2 + n]))
    cnt = [0] * (m + 1)
    have = 0
    best = n + 1
    best_l = -1
    left = 0
    for right in range(n):
        x = a[right]
        if cnt[x] == 0:
            have += 1
        cnt[x] += 1
        while have == m:
            length = right - left + 1
            if length < best:
                best = length
                best_l = left
            y = a[left]
            cnt[y] -= 1
            if cnt[y] == 0:
                have -= 1
            left += 1
    if best_l == -1:
        print(-1)
    else:
        print(best, best_l + 1)


main()
