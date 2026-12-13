import sys
from bisect import bisect_right

def main():
    data = sys.stdin.buffer.read().split()
    n, q = int(data[0]), int(data[1])
    a = sorted(map(int, data[2:2 + n]))
    pre = [0] * (n + 1)
    for i in range(n):
        pre[i + 1] = pre[i] + a[i]
    out = []
    for j in range(q):
        b = int(data[2 + n + j])
        k = bisect_right(pre, b) - 1
        out.append(f"{k} {b - pre[k]}")
    sys.stdout.write("\n".join(out) + "\n")

main()
