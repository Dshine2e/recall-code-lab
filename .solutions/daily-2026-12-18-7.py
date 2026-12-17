import sys
from bisect import bisect_left, bisect_right


def main():
    data = sys.stdin.buffer.read().split()
    n, q = int(data[0]), int(data[1])
    a = sorted(map(int, data[2:2 + n]))
    out = []
    idx = 2 + n
    for _ in range(q):
        lo, hi = int(data[idx]), int(data[idx + 1])
        idx += 2
        i = bisect_left(a, lo)
        j = bisect_right(a, hi)
        if i >= j:
            out.append("0 -1 -1")
        else:
            out.append(f"{j - i} {a[i]} {a[j - 1]}")
    sys.stdout.write("\n".join(out) + "\n")


main()
