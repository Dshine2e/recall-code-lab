import sys
data = sys.stdin.buffer.read().split()
n, d = int(data[0]), int(data[1])
h = sorted(map(int, data[2:2 + n]))
left = 0
pairs = 0
group = 0
for right in range(n):
    while h[right] - h[left] > d:
        left += 1
    pairs += right - left
    if right - left + 1 > group:
        group = right - left + 1
print(pairs)
print(group)
