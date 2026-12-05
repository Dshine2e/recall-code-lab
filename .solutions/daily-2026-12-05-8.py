import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, k = int(data[0]), int(data[1])
    ls = list(map(int, data[2:2 + 2 * n:2]))
    rs = [int(x) + 1 for x in data[3:3 + 2 * n:2]]  # 반열린 구간 [l, r+1)
    xs = sorted(set(ls) | set(rs))
    pos = {x: i for i, x in enumerate(xs)}
    delta = [0] * (len(xs) + 1)
    for l in ls:
        delta[pos[l]] += 1
    for r in rs:
        delta[pos[r]] -= 1
    ans = 0
    cover = 0
    for i in range(len(xs) - 1):
        cover += delta[i]
        if cover == k:
            ans += xs[i + 1] - xs[i]
    print(ans)


main()
