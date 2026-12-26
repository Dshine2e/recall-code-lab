import sys
from collections import deque
data = sys.stdin.buffer.read().split()
e, w, q = int(data[0]), int(data[1]), int(data[2])
pq = deque()  # (도착 시각, 승객 번호)
tq = deque()  # (도착 시각, 택시 번호)
ride = []
np = nt = 0
matched_taxi = 0
pos = 3
for _ in range(e):
    kind = data[pos]; t = int(data[pos + 1]); pos += 2
    if kind == b'P':
        np += 1
        ride.append(0)
        while tq and tq[0][0] + q < t:
            tq.popleft()
        if tq:
            ride[np - 1] = tq.popleft()[1]
            matched_taxi += 1
        else:
            pq.append((t, np))
    else:
        nt += 1
        while pq and pq[0][0] + w < t:
            pq.popleft()
        if pq:
            ride[pq.popleft()[1] - 1] = nt
            matched_taxi += 1
        else:
            tq.append((t, nt))
out = [str(x) for x in ride]
out.append(str(nt - matched_taxi))
print('\n'.join(out))
