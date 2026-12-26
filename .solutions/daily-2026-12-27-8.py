import sys
data = sys.stdin.buffer.read().split()
n = int(data[0])
a = list(map(int, data[1:1 + n]))
jumps = 0
cur_end = 0   # 지금 점프 수로 닿는 가장 먼 돌(0-based)
far = 0       # 한 번 더 뛰면 닿는 가장 먼 돌
i = 0
while cur_end < n - 1:
    while i <= cur_end:
        far = max(far, i + a[i])
        i += 1
    if far <= cur_end:
        break
    jumps += 1
    cur_end = min(far, n - 1)
if cur_end >= n - 1:
    print(jumps)
else:
    print(-1, cur_end + 1)
