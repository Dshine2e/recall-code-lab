import sys


def main():
    data = sys.stdin.read().split()
    n, g = int(data[0]), int(data[1])
    a = [int(x) for x in data[2:2 + n]]
    total = 0
    goal_days = 0
    cur = 0
    best = 0
    best_start = 0
    for i in range(n):
        total += a[i]
        if a[i] >= g:
            goal_days += 1
            cur += 1
            if cur > best:
                best = cur
                best_start = i - cur + 2  # 1번 날부터 센 시작 날
        else:
            cur = 0
    print(total)
    print(goal_days)
    print(best, best_start)


main()
