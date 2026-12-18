import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    p = data[1:1 + n]
    c = data[1 + n:1 + 2 * n]
    cnt = [0] * (n + 1)   # 사람 수 누적
    wsum = [0] * (n + 1)  # 사람 수 × 위치 누적
    for i in range(n):
        pi = int(p[i])
        ci = int(c[i])
        cnt[i + 1] = cnt[i] + ci
        wsum[i + 1] = wsum[i] + ci * pi
    q = int(data[1 + 2 * n])
    idx = 2 + 2 * n
    pos = [int(v) for v in p]
    out = []
    for _ in range(q):
        l, r, x = int(data[idx]), int(data[idx + 1]), int(data[idx + 2])
        idx += 3
        px = pos[x - 1]
        total = 0
        # 왼쪽 부분: 집 l..min(r, x)
        a = min(r, x)
        if a >= l:
            total += px * (cnt[a] - cnt[l - 1]) - (wsum[a] - wsum[l - 1])
        # 오른쪽 부분: 집 max(l, x+1)..r
        b = max(l, x + 1)
        if b <= r:
            total += (wsum[r] - wsum[b - 1]) - px * (cnt[r] - cnt[b - 1])
        out.append(total)
    sys.stdout.write("\n".join(map(str, out)) + "\n")


main()
