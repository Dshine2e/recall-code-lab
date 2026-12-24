import sys
from math import isqrt


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0]); q = int(data[1])
    total = n * n
    out = []
    pos = 2
    for _ in range(q):
        t = data[pos]
        if t == b"1":
            r = int(data[pos + 1]); c = int(data[pos + 2]); pos += 3
            k = min(r - 1, c - 1, n - r, n - c)
            m = n - 2 * k
            base = total - m * m
            top = left = k + 1
            bottom = right = k + m
            if m == 1:
                p = 0
            elif r == top:
                p = c - left
            elif c == right:
                p = (m - 1) + (r - top)
            elif r == bottom:
                p = 2 * (m - 1) + (right - c)
            else:
                p = 3 * (m - 1) + (bottom - r)
            out.append(str(base + p + 1))
        else:
            x = int(data[pos + 1]); pos += 2
            rest = total - x + 1          # 번호가 x 이상인 칸 수
            m = isqrt(rest)
            if m * m < rest:
                m += 1
            if (n - m) % 2:
                m += 1
            k = (n - m) // 2
            p = x - 1 - (total - m * m)
            top = left = k + 1
            bottom = right = k + m
            if m == 1:
                r, c = top, left
            elif p < m - 1:
                r, c = top, left + p
            elif p < 2 * (m - 1):
                r, c = top + (p - (m - 1)), right
            elif p < 3 * (m - 1):
                r, c = bottom, right - (p - 2 * (m - 1))
            else:
                r, c = bottom - (p - 3 * (m - 1)), left
            out.append(f"{r} {c}")
    sys.stdout.write("\n".join(out) + "\n")


main()
