import sys

def main():
    data = sys.stdin.buffer.read().split()
    n, k = int(data[0]), int(data[1])
    trees = sorted((int(data[2 + 2 * i]), int(data[3 + 2 * i])) for i in range(n))
    cnt = [0] * (k + 1)
    have = 0
    best = None
    best_left = None
    l = 0
    for r in range(n):
        t = trees[r][1]
        if cnt[t] == 0:
            have += 1
        cnt[t] += 1
        while have == k:
            span = trees[r][0] - trees[l][0]
            if best is None or span < best:
                best = span
                best_left = trees[l][0]
            lt = trees[l][1]
            cnt[lt] -= 1
            if cnt[lt] == 0:
                have -= 1
            l += 1
    print(best, best_left)

main()
