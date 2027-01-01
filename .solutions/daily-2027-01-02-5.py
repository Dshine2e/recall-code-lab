import sys
from collections import deque
data = sys.stdin.buffer.read().split()
n = int(data[0])
dq = deque(map(int, data[1:1 + n]))
score = [0, 0]
right_taken = 0
turn = 0
while dq:
    if dq[-1] > dq[0]:
        score[turn] += dq.pop()
        right_taken += 1
    else:
        score[turn] += dq.popleft()
    turn ^= 1
print(score[0], score[1])
print(right_taken)
