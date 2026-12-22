import sys
data = sys.stdin.buffer.read().split()
n = int(data[0])
a = list(map(int, data[1:1 + n]))
m = max(a)
cnt = [0] * (m + 1)
for x in a:
    cnt[x] += 1
for d in range(m, 0, -1):
    c = sum(cnt[d::d])
    if c >= 2:
        print(d)
        print(c * (c - 1) // 2)
        break
