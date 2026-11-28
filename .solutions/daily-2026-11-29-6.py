import sys

def main():
    data = sys.stdin.buffer.read().split()
    n, k = int(data[0]), int(data[1])
    a = data[2:2 + n]
    a = list(map(int, a))
    cnt = [0] * (k + 1)
    have = 0
    best_len, best_l = n + 1, -1
    l = 0
    for r in range(n):
        x = a[r]
        if cnt[x] == 0:
            have += 1
        cnt[x] += 1
        while have == k:
            if r - l + 1 < best_len:
                best_len, best_l = r - l + 1, l
            y = a[l]
            cnt[y] -= 1
            if cnt[y] == 0:
                have -= 1
            l += 1
    if best_l < 0:
        print(-1)
    else:
        print(best_len, best_l + 1)

main()
