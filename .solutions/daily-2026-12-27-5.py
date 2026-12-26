import sys, heapq
data = sys.stdin.buffer.read().split()
n, m, k = int(data[0]), int(data[1]), int(data[2])
a = sorted(map(int, data[3:3 + n]))
b = sorted(map(int, data[3 + n:3 + n + m]))
heap = [(a[0] + b[0], 0, 0)]
seen = {(0, 0)}
res = []
while len(res) < k:
    s, i, j = heapq.heappop(heap)
    res.append(s)
    if i + 1 < n and (i + 1, j) not in seen:
        seen.add((i + 1, j))
        heapq.heappush(heap, (a[i + 1] + b[j], i + 1, j))
    if j + 1 < m and (i, j + 1) not in seen:
        seen.add((i, j + 1))
        heapq.heappush(heap, (a[i] + b[j + 1], i, j + 1))
print(' '.join(map(str, res)))
