import sys
from collections import deque


def main():
    data = sys.stdin.buffer.read().split()
    n, q = int(data[0]), int(data[1])
    a = [int(x) for x in data[2:2 + 2 * n:2]]
    rem = [int(x) for x in data[3:3 + 2 * n:2]]
    done = [0] * n
    line = deque()
    time = 0
    nxt = 0
    finished = 0
    while finished < n:
        if not line:
            time = max(time, a[nxt])
        while nxt < n and a[nxt] <= time:
            line.append(nxt)
            nxt += 1
        cur = line.popleft()
        run = q if rem[cur] > q else rem[cur]
        time += run
        rem[cur] -= run
        # 차례가 끝난 순간까지 도착한 아이들이 먼저 줄을 선다
        while nxt < n and a[nxt] <= time:
            line.append(nxt)
            nxt += 1
        if rem[cur] > 0:
            line.append(cur)
        else:
            done[cur] = time
            finished += 1
    sys.stdout.write("\n".join(map(str, done)) + "\n")


main()
