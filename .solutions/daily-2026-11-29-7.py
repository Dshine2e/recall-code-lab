import sys
from collections import deque

def main():
    data = sys.stdin.buffer.read().split()
    n, c = int(data[0]), int(data[1])
    q = deque()          # start times of accepted customers not yet started at current time
    last_finish = 0
    served = 0
    left = 0
    max_wait = 0
    p = 2
    for _ in range(n):
        t = int(data[p]); s = int(data[p + 1]); p += 2
        while q and q[0] <= t:
            q.popleft()
        if last_finish <= t:
            start = t
        elif len(q) < c:
            start = last_finish
            q.append(start)
        else:
            left += 1
            continue
        served += 1
        last_finish = start + s
        if start - t > max_wait:
            max_wait = start - t
    print(served, left, last_finish, max_wait)

main()
