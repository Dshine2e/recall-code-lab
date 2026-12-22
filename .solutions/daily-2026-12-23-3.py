import sys
data = sys.stdin.read().split()
n = int(data[0])
h = [int(x) for x in data[1:1 + n]]
order = sorted(range(n), key=lambda i: (h[i], i))
line = [0] * n
lo, hi = 0, n - 1
for k, i in enumerate(order):
    if k % 2 == 0:
        line[lo] = i
        lo += 1
    else:
        line[hi] = i
        hi -= 1
print(" ".join(str(i + 1) for i in line))
gap = 0
for a in range(n - 1):
    gap = max(gap, abs(h[line[a]] - h[line[a + 1]]))
print(gap)
