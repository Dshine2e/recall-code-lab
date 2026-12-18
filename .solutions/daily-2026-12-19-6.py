import sys


def main():
    data = sys.stdin.buffer.read().split()
    h, w, m, k = int(data[0]), int(data[1]), int(data[2]), int(data[3])
    W2 = w + 2
    diff = [0] * ((h + 2) * W2)
    idx = 4
    for _ in range(m):
        r1, c1, r2, c2, t = (int(x) for x in data[idx:idx + 5])
        idx += 5
        diff[r1 * W2 + c1] += t
        diff[r1 * W2 + c2 + 1] -= t
        diff[(r2 + 1) * W2 + c1] -= t
        diff[(r2 + 1) * W2 + c2 + 1] += t
    # 가로로 한 번, 세로로 한 번 앞에서부터 더하기
    for i in range(1, h + 1):
        base = i * W2
        run = 0
        for j in range(1, w + 1):
            run += diff[base + j]
            diff[base + j] = run
    for i in range(2, h + 1):
        base = i * W2
        up = base - W2
        for j in range(1, w + 1):
            diff[base + j] += diff[up + j]
    empty = at_least = 0
    best, best_cnt = -1, 0
    for i in range(1, h + 1):
        base = i * W2
        for v in diff[base + 1:base + w + 1]:
            if v == 0:
                empty += 1
            if v >= k:
                at_least += 1
            if v > best:
                best, best_cnt = v, 1
            elif v == best:
                best_cnt += 1
    print(empty)
    print(at_least)
    print(best, best_cnt)


main()
