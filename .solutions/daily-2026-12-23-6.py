import sys
data = sys.stdin.buffer.read().split()
n, m, x = int(data[0]), int(data[1]), int(data[2])
a = sorted(map(int, data[3:3 + n]))
b = sorted(map(int, data[3 + n:3 + n + m]))
i, j = 0, m - 1
ans = 0
while i < n and j >= 0:
    s = a[i] + b[j]
    if s < x:
        i += 1
    elif s > x:
        j -= 1
    else:
        va, vb = a[i], b[j]
        ca = 0
        while i < n and a[i] == va:
            i += 1
            ca += 1
        cb = 0
        while j >= 0 and b[j] == vb:
            j -= 1
            cb += 1
        ans += ca * cb
print(ans)
