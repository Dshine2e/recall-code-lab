import sys


def main():
    data = sys.stdin.buffer.read().split()
    h, w = int(data[0]), int(data[1])
    idx = 2
    W1 = w + 1
    pre = [0] * ((h + 1) * W1)
    for i in range(1, h + 1):
        row_sum = 0
        base = i * W1
        up = base - W1
        for j in range(1, w + 1):
            row_sum += int(data[idx])
            idx += 1
            pre[base + j] = pre[up + j] + row_sum
    q = int(data[idx])
    idx += 1
    out = []
    for _ in range(q):
        r = int(data[idx]) - 1
        c = int(data[idx + 1]) - 1
        s = int(data[idx + 2])
        idx += 3
        # 변 길이 k 의 정사각형: 행 r..r+k-1, 열 c..c+k-1 (0-based)
        lo, hi = 0, min(h - r, w - c)
        top = r * W1
        while lo < hi:
            k = (lo + hi + 1) // 2
            bot = (r + k) * W1
            total = pre[bot + c + k] - pre[top + c + k] - pre[bot + c] + pre[top + c]
            if total <= s:
                lo = k
            else:
                hi = k - 1
        out.append(lo)
    sys.stdout.write("\n".join(map(str, out)) + "\n")


main()
