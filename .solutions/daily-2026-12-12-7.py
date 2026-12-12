import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, limit = int(data[0]), int(data[1])
    delta = {}
    idx = 2
    for _ in range(n):
        s, e, p = int(data[idx]), int(data[idx + 1]), int(data[idx + 2])
        idx += 3
        delta[s] = delta.get(s, 0) + p
        delta[e] = delta.get(e, 0) - p
    times = sorted(delta)
    cur = 0
    best = -1
    best_t = 0
    over = 0
    for k in range(len(times) - 1):
        t = times[k]
        cur += delta[t]  # 같은 시각의 사건을 모두 반영한 뒤에 본다
        if cur > best:
            best = cur
            best_t = t
        if cur > limit:
            over += times[k + 1] - t
    print(best, best_t)
    print(over)


main()
